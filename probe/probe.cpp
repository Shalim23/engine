module probe;

import std;

namespace probe
{
std::string greeting()
{
    return std::format("C++ {}", __cplusplus);
}
} // namespace probe
