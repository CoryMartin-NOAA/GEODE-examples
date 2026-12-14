cmake_minimum_required(VERSION 3.18)

project(IODA_GEODE_Operational_Tests LANGUAGES NONE)

enable_testing()

if(NOT DEFINED IODA_GEODE_TEST_EXECUTABLE)
    message(FATAL_ERROR
        "Set IODA_GEODE_TEST_EXECUTABLE to the path of the ioda_reader_geode executable."
    )
endif()

if(NOT EXISTS "${IODA_GEODE_TEST_EXECUTABLE}")
    message(FATAL_ERROR
        "IODA GEODE reader test executable not found: "
        "${IODA_GEODE_TEST_EXECUTABLE}\n"
        "Set IODA_GEODE_TEST_EXECUTABLE to its location."
    )
endif()

add_test(
    NAME ioda_reader_geode
    COMMAND
        "${IODA_GEODE_TEST_EXECUTABLE}"
        "${CMAKE_CURRENT_LIST_DIR}/iodatest_reader_geode.yaml"
)

set_tests_properties(ioda_reader_geode PROPERTIES
    WORKING_DIRECTORY "${CMAKE_CURRENT_LIST_DIR}"
)
