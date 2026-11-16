# C++ decisions

```cpp
#include <optional>
class Quantity {
    int value_;
    explicit Quantity(int value) : value_(value) {}
public:
    static std::optional<Quantity> make(int value) {
        if (value <= 0) return std::nullopt;
        return Quantity{value};
    }
    int value() const { return value_; }
};
```

This C++17-compatible complete type models one construction invariant. A richer error requires an appropriate result representation. Test zero, negatives and valid values; checked arithmetic and upper limits remain separate requirements.

A function returning `std::string_view` into a local `std::string` dangles even though both types compile. An owning string is often the correct return type. The same applies to a span into a vector that reallocates.

Use ASan/UBSan/TSan where supported and relevant to the changed behavior. A clean sanitizer run covers only the executed paths. Compiler warnings and style checks are not exhaustive UB detection.

Primary reference: [ISO C++ working draft](https://eel.is/c++draft/).
