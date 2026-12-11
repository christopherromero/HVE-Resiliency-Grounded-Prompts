"""Replacement code for targets whose dependencies or design were withdrawn or superseded by the Human SME amendments."""

TGT_001_07_CODE = """// Illustrative proposal only.
package com.albertsons.meitem.goldenrecord.health;

import org.bson.Document;
import org.junit.jupiter.api.Test;
import org.springframework.boot.actuate.autoconfigure.availability.AvailabilityHealthContributorAutoConfiguration;
import org.springframework.boot.actuate.autoconfigure.availability.AvailabilityProbesAutoConfiguration;
import org.springframework.boot.actuate.autoconfigure.data.mongo.MongoHealthContributorAutoConfiguration;
import org.springframework.boot.actuate.autoconfigure.health.HealthContributorAutoConfiguration;
import org.springframework.boot.actuate.autoconfigure.health.HealthEndpointAutoConfiguration;
import org.springframework.boot.actuate.health.Health;
import org.springframework.boot.actuate.health.HealthEndpoint;
import org.springframework.boot.actuate.health.HealthEndpointGroup;
import org.springframework.boot.actuate.health.HealthEndpointGroups;
import org.springframework.boot.actuate.health.HealthIndicator;
import org.springframework.boot.actuate.health.Status;
import org.springframework.boot.autoconfigure.AutoConfigurations;
import org.springframework.boot.autoconfigure.availability.ApplicationAvailabilityAutoConfiguration;
import org.springframework.boot.availability.AvailabilityChangeEvent;
import org.springframework.boot.availability.LivenessState;
import org.springframework.boot.availability.ReadinessState;
import org.springframework.boot.env.YamlPropertySourceLoader;
import org.springframework.boot.test.context.runner.WebApplicationContextRunner;
import org.springframework.context.ApplicationContext;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.core.env.EnumerablePropertySource;
import org.springframework.core.env.MapPropertySource;
import org.springframework.core.env.PropertySource;
import org.springframework.core.io.ClassPathResource;
import org.springframework.dao.DataAccessResourceFailureException;
import org.springframework.data.mongodb.core.MongoTemplate;

import java.io.IOException;
import java.io.UncheckedIOException;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

import static org.assertj.core.api.Assertions.assertThat;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

/**
 * Probe groups as declared in the real application.yml. Stand-ins replace the mongo, db and mail contributors so the
 * group behavior is checked without a database; the last test uses Spring Boot's own MongoDB contributor over two
 * templates, as the application defines them.
 */
class ProbeGroupsConfigurationTest {

    private static final Map<String, Object> MANAGEMENT = managementKeysOfApplicationYml();

    private static final AutoConfigurations HEALTH = AutoConfigurations.of(ApplicationAvailabilityAutoConfiguration.class,
            AvailabilityHealthContributorAutoConfiguration.class, AvailabilityProbesAutoConfiguration.class,
            HealthContributorAutoConfiguration.class, HealthEndpointAutoConfiguration.class);

    private final WebApplicationContextRunner runner = new WebApplicationContextRunner()
            .withConfiguration(HEALTH)
            .withInitializer(context -> context.getEnvironment().getPropertySources()
                    .addFirst(new MapPropertySource("applicationYmlManagement", MANAGEMENT)))
            .withUserConfiguration(MongoAndMail.class);

    @Test
    void applicationYmlDeclaresTheProbeGroupsAndTheBuiltInContributors() {
        assertThat(MANAGEMENT)
                .containsEntry("management.endpoint.health.probes.enabled", "true")
                .containsEntry("management.endpoint.health.validate-group-membership", "false")
                .containsEntry("management.endpoint.health.group.liveness.include", "livenessState")
                .containsEntry("management.endpoint.health.group.readiness.include", "readinessState,mongo,db")
                .containsEntry("management.health.mongo.enabled", "true")
                .containsEntry("management.health.db.enabled", "true");
    }

    @Test
    void groupsContainExactlyTheIntendedContributorsAndStartWithoutDb2() {
        runner.run(context -> {
            assertThat(context).hasNotFailed();
            HealthEndpointGroups groups = context.getBean(HealthEndpointGroups.class);
            HealthEndpointGroup readiness = groups.get("readiness");
            HealthEndpointGroup liveness = groups.get("liveness");
            for (String member : List.of("readinessState", "mongo", "db")) {
                assertThat(readiness.isMember(member)).as(member).isTrue();
            }
            for (String outside : List.of("mail", "livenessState", "attributeMappings", "ping")) {
                assertThat(readiness.isMember(outside)).as(outside).isFalse();
            }
            assertThat(liveness.isMember("livenessState")).isTrue();
            for (String outside : List.of("mongo", "db", "mail", "readinessState", "attributeMappings")) {
                assertThat(liveness.isMember(outside)).as(outside).isFalse();
            }
        });
    }

    @Test
    void readinessFollowsMongoWhileLivenessStaysUpAndRecoversWithoutRestart() {
        runner.run(context -> {
            acceptTraffic(context);
            HealthEndpoint health = context.getBean(HealthEndpoint.class);
            Switchable mongo = context.getBean("mongoHealthIndicator", Switchable.class);
            assertThat(health.healthForPath("readiness").getStatus()).isEqualTo(Status.UP);

            mongo.set(Health.down().withDetail("error", "MongoTimeoutException").build());
            assertThat(health.healthForPath("readiness").getStatus()).isEqualTo(Status.DOWN);
            assertThat(health.healthForPath("liveness").getStatus()).isEqualTo(Status.UP);

            mongo.set(Health.up().build());
            assertThat(health.healthForPath("readiness").getStatus()).isEqualTo(Status.UP);
        });
    }

    @Test
    void mailOutageDoesNotChangeReadiness() {
        runner.run(context -> {
            acceptTraffic(context);
            context.getBean("mailHealthIndicator", Switchable.class).set(Health.down().build());
            assertThat(context.getBean(HealthEndpoint.class).healthForPath("readiness").getStatus()).isEqualTo(Status.UP);
        });
    }

    @Test
    void enabledDb2JoinsReadinessButNeverLiveness() {
        runner.withUserConfiguration(Db2Enabled.class).run(context -> {
            acceptTraffic(context);
            HealthEndpoint health = context.getBean(HealthEndpoint.class);
            context.getBean("dbHealthIndicator", Switchable.class).set(Health.down().build());
            assertThat(health.healthForPath("readiness").getStatus()).isEqualTo(Status.DOWN);
            assertThat(health.healthForPath("liveness").getStatus()).isEqualTo(Status.UP);
        });
    }

    @Test
    void springBootMongoContributorOverBothTemplatesDrivesReadiness() {
        MongoTemplate goldenRecord = mock(MongoTemplate.class);
        MongoTemplate source = mock(MongoTemplate.class);
        when(goldenRecord.executeCommand(anyString())).thenReturn(new Document("maxWireVersion", 21));
        when(source.executeCommand(anyString())).thenThrow(new DataAccessResourceFailureException("no server selected"));
        new WebApplicationContextRunner()
                .withConfiguration(HEALTH.and(AutoConfigurations.of(MongoHealthContributorAutoConfiguration.class)))
                .withInitializer(context -> context.getEnvironment().getPropertySources()
                        .addFirst(new MapPropertySource("applicationYmlManagement", MANAGEMENT)))
                .withBean("meitemGoldenrecordMongoTemplate", MongoTemplate.class, () -> goldenRecord)
                .withBean("meitemDevMongoTemplate", MongoTemplate.class, () -> source)
                .run(context -> {
                    acceptTraffic(context);
                    HealthEndpoint health = context.getBean(HealthEndpoint.class);
                    assertThat(context.getBean(HealthEndpointGroups.class).get("readiness").isMember("mongo")).isTrue();
                    assertThat(health.healthForPath("readiness").getStatus()).isEqualTo(Status.DOWN);
                    assertThat(health.healthForPath("liveness").getStatus()).isEqualTo(Status.UP);
                });
    }

    private static void acceptTraffic(ApplicationContext context) {
        AvailabilityChangeEvent.publish(context, ReadinessState.ACCEPTING_TRAFFIC);
        AvailabilityChangeEvent.publish(context, LivenessState.CORRECT);
    }

    private static Map<String, Object> managementKeysOfApplicationYml() {
        try {
            Map<String, Object> values = new LinkedHashMap<>();
            for (PropertySource<?> source : new YamlPropertySourceLoader().load("application.yml", new ClassPathResource("application.yml"))) {
                if (source instanceof EnumerablePropertySource<?> enumerable) {
                    for (String name : enumerable.getPropertyNames()) {
                        if (name.startsWith("management.")) {
                            values.put(name, String.valueOf(enumerable.getProperty(name)));
                        }
                    }
                }
            }
            return values;
        } catch (IOException ex) {
            throw new UncheckedIOException(ex);
        }
    }

    /** Health contributor whose state the test sets; the bean name minus "HealthIndicator" is the contributor name. */
    static final class Switchable implements HealthIndicator {

        private volatile Health health = Health.up().build();

        void set(Health health) {
            this.health = health;
        }

        @Override
        public Health health() {
            return health;
        }
    }

    @Configuration(proxyBeanMethods = false)
    static class MongoAndMail {

        @Bean
        Switchable mongoHealthIndicator() {
            return new Switchable();
        }

        @Bean
        Switchable mailHealthIndicator() {
            return new Switchable();
        }
    }

    @Configuration(proxyBeanMethods = false)
    static class Db2Enabled {

        @Bean
        Switchable dbHealthIndicator() {
            return new Switchable();
        }
    }
}"""

TGT_001_07_NARRATIVE = ("Loads the management keys of the real application.yml into a web context runner. It pins the declared keys, checks "
                        "that readiness contains exactly readinessState, mongo and db and liveness only livenessState, and that the context "
                        "starts while no db contributor exists (Db2 disabled). With stand-in contributors it shows that readiness turns DOWN "
                        "while MongoDB is down and back UP without a restart, that liveness stays UP, that a mail outage never changes "
                        "readiness, and that an enabled Db2 joins readiness only. A last case uses Spring Boot's own MongoDB contributor over "
                        "two templates named like the application's and shows that one unreachable database makes readiness DOWN.")

# (old, new, expected count) replacements applied to the existing illustrative code.
TGT_002_10_EDITS = [
    ("import com.albertsons.meitem.goldenrecord.concurrency.BoundedExecutors;\nimport com.albertsons.meitem.goldenrecord.concurrency.WorkExecutors;\n", "", 1),
    ("    private final WorkExecutors workExecutors = new WorkExecutors(1, 1, null, 1, null, null, null, \"\");\n", "", 1),
    ("        ReflectionTestUtils.setField(service, \"workExecutors\", workExecutors);\n", "", 1),
    ("        requestThread.shutdownNow();\n        workExecutors.destroy();\n", "        requestThread.shutdownNow();\n        scanExecutor().shutdownNow();\n", 1),
    ("        assertThat(BoundedExecutors.shutdownAndAwait(workExecutors.healthClaimsScan(), Duration.ofSeconds(5))).isTrue();\n",
     "        ExecutorService scans = scanExecutor();\n        scans.shutdown();\n        assertThat(scans.awaitTermination(5, TimeUnit.SECONDS)).isTrue();\n", 1),
    ("                anyBoolean(), nullable(String.class), nullable(String.class), anyInt());\n    }\n}",
     "                anyBoolean(), nullable(String.class), nullable(String.class), anyInt());\n    }\n\n"
     "    /** The service's existing comparison pool, which runs the scan. */\n"
     "    private ExecutorService scanExecutor() {\n        return (ExecutorService) ReflectionTestUtils.getField(service, \"executor\");\n    }\n}", 1),
]

_EXEC_IMPORT = ("import java.util.List;\nimport java.util.Map;\n", "import java.util.List;\nimport java.util.Map;\nimport java.util.concurrent.ExecutorService;\n", 1)
TGT_017_11_EDITS = [
    ("import com.albertsons.meitem.goldenrecord.concurrency.WorkExecutors;\n", "", 1),
    _EXEC_IMPORT,
    ("        WorkExecutors workExecutors = new WorkExecutors(1, 1, null, 1, null, null, null, \"\");\n        ReflectionTestUtils.setField(service, \"workExecutors\", workExecutors);\n", "", 1),
    ("        workExecutors.destroy();\n", "        ((ExecutorService) ReflectionTestUtils.getField(service, \"executor\")).shutdownNow();\n", 1),
]
TGT_017_13_EDITS = list(TGT_017_11_EDITS)
TGT_017_14_EDITS = [
    ("    private static final String TOPIC = \"golden-record-items-cap\";\n",
     "    // The topic the statistics listeners subscribe to today.\n    private static final String TOPIC = \"MEITEM-GOLDEN-RECORD\";\n", 1),
    ("        service.bindOriginTopics(List.of(TOPIC));\n", "", 1),
]
TGT_018_11_CODE = """// Illustrative proposal only.
package com.albertsons.meitem.goldenrecord.telemetry;

import io.micrometer.core.instrument.Counter;
import io.micrometer.core.instrument.simple.SimpleMeterRegistry;
import org.junit.jupiter.api.Test;

import static org.assertj.core.api.Assertions.assertThat;

class RegionMetricsConfigurationTest {

    @Test
    void addsTheTrimmedRegionTagWhenTheRegionIsSet() {
        SimpleMeterRegistry registry = new SimpleMeterRegistry();
        new RegionMetricsConfiguration().regionCommonTag(" region-a ").customize(registry);
        Counter counter = registry.counter("test.requests");
        assertThat(counter.getId().getTag("region")).isEqualTo("region-a");
    }

    @Test
    void addsNoTagWhenTheRegionIsBlankOrMissing() {
        for (String unset : new String[] {"", "   ", null}) {
            SimpleMeterRegistry registry = new SimpleMeterRegistry();
            new RegionMetricsConfiguration().regionCommonTag(unset).customize(registry);
            assertThat(registry.counter("test.requests").getId().getTags()).as(String.valueOf(unset)).isEmpty();
        }
    }
}"""
TGT_018_11_NARRATIVE = "A set region adds the trimmed region tag to new meters; a blank or missing region adds no tag at all."

TGT_020_05_EDITS = [
    ("    public static Map<String, String> fullApplication(MongoEndpoint mongo, String kafkaBootstrapServers, String regionId,\n"
     "                                                      List<String> originTopics) {\n",
     "    public static Map<String, String> fullApplication(MongoEndpoint mongo, String kafkaBootstrapServers, String regionId) {\n", 1),
    ("        settings.put(\"GOLDENRECORD_KAFKA_ORIGIN_TOPICS\", String.join(\",\", originTopics));\n", "", 1),
    ("        // Short test values for the dedicated readiness check of the golden record database (all five or none).\n"
     "        settings.put(\"GOLDENRECORD_HEALTH_MONGO_SERVER_SELECTION_TIMEOUT\", \"2s\");\n"
     "        settings.put(\"GOLDENRECORD_HEALTH_MONGO_CONNECT_TIMEOUT\", \"1s\");\n"
     "        settings.put(\"GOLDENRECORD_HEALTH_MONGO_SOCKET_TIMEOUT\", \"2s\");\n"
     "        settings.put(\"GOLDENRECORD_HEALTH_MONGO_CHECK_TIMEOUT\", \"3s\");\n"
     "        settings.put(\"GOLDENRECORD_HEALTH_MONGO_MIN_CHECK_INTERVAL\", \"1s\");\n", "", 1),
    ("import java.util.LinkedHashMap;\nimport java.util.List;\nimport java.util.Map;\nimport java.util.UUID;\n",
     "import java.util.LinkedHashMap;\nimport java.util.Map;\nimport java.util.UUID;\n", 1),
    ("                new AssuranceSettings.MongoEndpoint(\"127.0.0.1:27017\", \"assurance\", \"not-used\"), \"127.0.0.1:9092\",\n"
     "                \"assurance-a\", List.of(\"assurance-golden-record-a\", \"assurance-golden-record-b\"));\n",
     "                new AssuranceSettings.MongoEndpoint(\"127.0.0.1:27017\", \"assurance\", \"not-used\"), \"127.0.0.1:9092\",\n"
     "                \"assurance-a\");\n", 1),
    ("import org.junit.jupiter.api.Test;\n\nimport java.util.List;\nimport java.util.Map;\nimport java.util.Set;\n",
     "import org.junit.jupiter.api.Test;\n\nimport java.util.Map;\nimport java.util.Set;\n", 1),
]
TGT_020_05_NARRATIVE = (
    "Shared harness that runs without Docker. RequiredSettings reads application.yml from the classpath and lists every placeholder "
    "without a default. AssuranceSettings supplies all of them for a test that starts the whole application: both MongoDB endpoints "
    "point at the test replica set, Kafka uses the test broker with PLAINTEXT, the region is a test value, random credentials replace "
    "the defaults, the majority write timeout gets a test value, and the mail and publish hosts point at a closed loopback port. Email "
    "reports are switched off and Db2 stays disabled. The test proves the placeholder detection and fails as soon as application.yml "
    "gains a required setting that the harness does not supply, so the container suites never depend on the build machine's environment "
    "or on the test resource file of another application. It lives in the container test source set and needs no Docker, so it runs in "
    "every build through check.")

TGT_020_08_EDITS = [
    ("    private static final List<String> ORIGIN_TOPICS = List.of(\"assurance-golden-record-a\", \"assurance-golden-record-b\");\n",
     "    // The topic the statistics listeners subscribe to today.\n    private static final List<String> TOPICS = List.of(\"MEITEM-GOLDEN-RECORD\");\n", 1),
    ("        kafka.createTopics(ORIGIN_TOPICS);\n", "        kafka.createTopics(TOPICS);\n", 1),
    ("                AssuranceSettings.fullApplication(mongo.endpoint(), kafka.bootstrapServers(), \"assurance-a\", ORIGIN_TOPICS));\n",
     "                AssuranceSettings.fullApplication(mongo.endpoint(), kafka.bootstrapServers(), \"assurance-a\"));\n", 1),
    (" * The whole application against a TLS replica set. Readiness follows whether the driver can still select a server,\n"
     " * liveness never depends on MongoDB, golden record writes ask for majority acknowledgement, and the same running process\n"
     " * recovers after a primary election or an outage without a restart.\n",
     " * The whole application against a TLS replica set. Readiness follows Spring Boot's MongoDB health contributor, liveness\n"
     " * never depends on MongoDB, golden record writes ask for majority acknowledgement, and the same running process recovers\n"
     " * after a primary election or an outage without a restart.\n", 1),
    ("    void primaryStepDownFailsWritesRecoverablyAndKeepsThePodReady() throws Exception {\n",
     "    void primaryStepDownFailsWritesRecoverablyKeepsLivenessAndRecoversAfterTheElection() throws Exception {\n", 1),
    ("            // The member is still reachable, so server selection succeeds and the pod stays ready.\n"
     "            await().during(Duration.ofSeconds(5)).atMost(Duration.ofSeconds(10)).pollInterval(Duration.ofMillis(500))\n"
     "                    .until(() -> application.managementStatus(READINESS) == 200);\n",
     "            // Liveness never depends on MongoDB; readiness may drop while no primary is selectable for longer than server selection.\n"
     "            assertThat(application.managementStatus(LIVENESS)).isEqualTo(200);\n", 1),
    ("        assertThat(template.findById(afterElection, Document.class, PROBE_COLLECTION)).isNotNull();\n",
     "        assertThat(template.findById(afterElection, Document.class, PROBE_COLLECTION)).isNotNull();\n"
     "        await().atMost(Duration.ofMinutes(1)).pollInterval(Duration.ofSeconds(1))\n"
     "                .until(() -> application.managementStatus(READINESS) == 200);\n", 1),
]
TGT_020_08_NARRATIVE = (
    "Container suite that starts the whole application against the TLS replica set. It checks that both probes are UP while a primary "
    "exists, that a golden record write reaches the server with majority write concern and the configured write timeout, and that after "
    "a forced primary step-down liveness stays 200, a write during the step-down fails with a handled data-access error instead of "
    "hanging, and the same running process writes again and reports ready again after the election. Readiness follows Spring Boot's "
    "MongoDB health contributor, which needs a selectable primary, so it may drop during an election that outlasts server selection. "
    "When the container is paused, readiness turns unavailable while liveness stays 200, and after the container resumes readiness "
    "returns to 200 without a restart. One replica set shows election and outage recovery; it does not show how losing one zone's "
    "primary affects the other zones of a sharded global cluster.")
TGT_020_08_NEED_001 = ("Readiness group readinessState,mongo,db with Spring Boot's built-in MongoDB contributor over both templates "
                       "(validate-group-membership false; Db2 stays disabled in the suite): readiness is 200 while MongoDB answers, turns "
                       "5xx when MongoDB is unreachable, and returns to 200 afterwards without a restart; liveness stays livenessState only")

TGT_021_07_CODE = """// Illustrative proposal only.
package com.albertsons.meitem.goldenrecord.controller;

import com.albertsons.meitem.goldenrecord.document.GoldenItemRecord;
import com.albertsons.meitem.goldenrecord.repository.GoldenItemRecordRepository;
import com.albertsons.meitem.goldenrecord.service.GoldenItemRecordService;
import com.mongodb.MongoClientSettings;
import com.mongodb.client.MongoCollection;
import org.bson.BsonDocument;
import org.bson.BsonObjectId;
import org.bson.Document;
import org.bson.conversions.Bson;
import org.bson.types.ObjectId;
import org.junit.jupiter.api.Test;
import org.mockito.ArgumentCaptor;
import org.springframework.data.mongodb.core.MongoTemplate;
import org.springframework.data.mongodb.core.convert.MappingMongoConverter;
import org.springframework.data.mongodb.core.convert.NoOpDbRefResolver;
import org.springframework.data.mongodb.core.mapping.MongoMappingContext;
import org.springframework.http.ResponseEntity;
import org.springframework.test.util.ReflectionTestUtils;

import java.util.Map;
import java.util.Optional;

import static org.assertj.core.api.Assertions.assertThat;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.times;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class GoldenItemRecordReplaceIfUnchangedTest {

    private static final String ID = "65a1b2c3d4e5f60718293a4b";

    private static GoldenItemRecord stored() {
        GoldenItemRecord record = new GoldenItemRecord("012345678905", "item-1");
        record.setId(ID);
        record.setRawDocument(new Document("_id", new ObjectId(ID)).append("upc", "012345678905"));
        return record;
    }

    @Test
    @SuppressWarnings("unchecked")
    void replaceAppliesOnlyWhileTheStoredDocumentIsUnchanged() {
        MongoTemplate template = mock(MongoTemplate.class);
        MongoCollection<Document> collection = mock(MongoCollection.class);
        MappingMongoConverter converter = new MappingMongoConverter(NoOpDbRefResolver.INSTANCE, new MongoMappingContext());
        converter.afterPropertiesSet();
        when(template.getConverter()).thenReturn(converter);
        when(template.getCollection("gr_goldenitemrecord")).thenReturn(collection);
        when(collection.findOneAndReplace(any(Bson.class), any(Document.class))).thenReturn(new Document(), (Document) null);
        GoldenItemRecordService service = new GoldenItemRecordService();
        ReflectionTestUtils.setField(service, "mongoTemplate", template);
        ReflectionTestUtils.setField(service, "repository", mock(GoldenItemRecordRepository.class));

        GoldenItemRecord replacement = new GoldenItemRecord("012345678905", "item-1");
        replacement.setId(ID);
        assertThat(service.replaceIfUnchanged(replacement, stored())).contains(replacement);
        assertThat(service.replaceIfUnchanged(replacement, stored())).isEmpty();

        ArgumentCaptor<Bson> filter = ArgumentCaptor.forClass(Bson.class);
        verify(collection, times(2)).findOneAndReplace(filter.capture(), any(Document.class));
        BsonDocument rendered = filter.getValue().toBsonDocument(BsonDocument.class, MongoClientSettings.getDefaultCodecRegistry());
        assertThat(rendered.toJson()).contains("$expr").contains("$$ROOT");
        assertThat(rendered.getArray("$and")).contains(new BsonDocument("_id", new BsonObjectId(new ObjectId(ID))));
    }

    @Test
    @SuppressWarnings("unchecked")
    void changedRecordAnswersConflict() {
        GoldenItemRecordService service = mock(GoldenItemRecordService.class);
        GoldenItemRecordController controller = new GoldenItemRecordController();
        ReflectionTestUtils.setField(controller, "service", service);
        GoldenItemRecord body = new GoldenItemRecord("012345678905", "item-1");
        when(service.findById(ID)).thenReturn(Optional.of(stored()));
        when(service.replaceIfUnchanged(eq(body), any(GoldenItemRecord.class))).thenReturn(Optional.empty());

        ResponseEntity<?> response = controller.updateRecord(ID, body);

        assertThat(response.getStatusCode().value()).isEqualTo(409);
        assertThat((Map<String, String>) response.getBody()).containsKey("error");
    }
}"""
TGT_021_07_NARRATIVE = "Checks the conditional replace (applied, skipped, whole-document filter on the stored id) and the 409 answer of the endpoint."

TGT_011_10_EDITS = [
    ("// the record and the attribute path, so a repeated request does not add a second row. Two additions to the method as the\n"
     "// edit-and-audit changes leave it; every other statement, including the failure report and the transaction check, stays.\n",
     "// the record and the attribute path, so a repeated request does not add a second row. Two additions to the existing method;\n"
     "// every other statement stays.\n", 1),
    ("    // New first statement of the catch block, after the transaction check where that check exists:\n",
     "    // New first statement of the catch block:\n", 1),
]
