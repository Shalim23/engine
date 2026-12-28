cmake_minimum_required(VERSION 4.5)
project(engine LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
set(CMAKE_CXX_MODULE_STD ON)
set(CMAKE_MSVC_RUNTIME_LIBRARY "MultiThreaded$<$<CONFIG:Debug>:Debug>")

add_executable(probe probe/main.cpp probe/probe.cpp)
target_sources(probe PRIVATE FILE_SET CXX_MODULES FILES probe/probe.cppm probe/greeting.cppm)
