#include <gtest/gtest.h>
#include "result_writer.h"

using namespace openrv;

TEST(ResultWriterTest, JsonEscapeNormalString) {
    EXPECT_EQ(json_escape("Hello World!"), "Hello World!");
    EXPECT_EQ(json_escape("openrv-bench-1.0"), "openrv-bench-1.0");
    EXPECT_EQ(json_escape(""), "");
}

TEST(ResultWriterTest, JsonEscapeSpecialCharacters) {
    EXPECT_EQ(json_escape("\""), "\\\"");
    EXPECT_EQ(json_escape("\\"), "\\\\");
    EXPECT_EQ(json_escape("\n"), "\\n");
    EXPECT_EQ(json_escape("\r"), "\\r");
    EXPECT_EQ(json_escape("\t"), "\\t");

    // Combinations
    EXPECT_EQ(json_escape("Line1\nLine2"), "Line1\\nLine2");
    EXPECT_EQ(json_escape("C:\\path\\to\\file"), "C:\\\\path\\\\to\\\\file");
    EXPECT_EQ(json_escape("He said \"Hello\""), "He said \\\"Hello\\\"");
}

TEST(ResultWriterTest, JsonEscapeControlCharacters) {
    EXPECT_EQ(json_escape("\x01"), "\\u0001");
    EXPECT_EQ(json_escape("\x08"), "\\u0008");
    EXPECT_EQ(json_escape("\x1F"), "\\u001f");
}


TEST(ResultWriterTest, MetricToJsonDouble) {
    Metric m;
    m.name = "score";
    m.unit = "pts";
    m.description = "Total score";
    m.value = 12.345;

    std::string expected =
        "  {\n"
        "    \"name\": \"score\",\n"
        "    \"unit\": \"pts\",\n"
        "    \"desc\": \"Total score\",\n"
        "    \"value\": 12.345\n"
        "  }";

    EXPECT_EQ(metric_to_json(m), expected);
}

TEST(ResultWriterTest, MetricToJsonDoubleRounding) {
    Metric m;
    m.name = "duration";
    m.unit = "sec";
    m.description = "Run time";
    m.value = 12.3456;

    std::string expected =
        "  {\n"
        "    \"name\": \"duration\",\n"
        "    \"unit\": \"sec\",\n"
        "    \"desc\": \"Run time\",\n"
        "    \"value\": 12.346\n"
        "  }";

    EXPECT_EQ(metric_to_json(m), expected);
}

TEST(ResultWriterTest, MetricToJsonInt64) {
    Metric m;
    m.name = "iterations";
    m.unit = "count";
    m.description = "Loop iterations";
    m.value = static_cast<int64_t>(1000000000LL);

    std::string expected =
        "  {\n"
        "    \"name\": \"iterations\",\n"
        "    \"unit\": \"count\",\n"
        "    \"desc\": \"Loop iterations\",\n"
        "    \"value\": 1000000000\n"
        "  }";

    EXPECT_EQ(metric_to_json(m), expected);
}

TEST(ResultWriterTest, MetricToJsonString) {
    Metric m;
    m.name = "cpu_model";
    m.unit = "";
    m.description = "CPU Model Name";
    m.value = std::string("Intel Core i9\n\"Alder Lake\"");

    std::string expected =
        "  {\n"
        "    \"name\": \"cpu_model\",\n"
        "    \"unit\": \"\",\n"
        "    \"desc\": \"CPU Model Name\",\n"
        "    \"value\": \"Intel Core i9\\n\\\"Alder Lake\\\"\"\n"
        "  }";

    EXPECT_EQ(metric_to_json(m), expected);
}

TEST(ResultWriterTest, MetricToJsonBool) {
    Metric m1;
    m1.name = "supported";
    m1.unit = "";
    m1.description = "Feature supported";
    m1.value = true;

    std::string expected1 =
        "  {\n"
        "    \"name\": \"supported\",\n"
        "    \"unit\": \"\",\n"
        "    \"desc\": \"Feature supported\",\n"
        "    \"value\": true\n"
        "  }";

    EXPECT_EQ(metric_to_json(m1), expected1);

    Metric m2;
    m2.name = "failed";
    m2.unit = "";
    m2.description = "Test failed";
    m2.value = false;

    std::string expected2 =
        "  {\n"
        "    \"name\": \"failed\",\n"
        "    \"unit\": \"\",\n"
        "    \"desc\": \"Test failed\",\n"
        "    \"value\": false\n"
        "  }";

    EXPECT_EQ(metric_to_json(m2), expected2);
}
