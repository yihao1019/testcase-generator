---
name: testcase-generator
description: "根据需求描述或代码功能自动生成测试用例。支持多种测试框架（JUnit、Pytest、Jest等），输出可直接运行的测试代码。"
---

# Testcase Generator Skill

根据输入的代码、函数或需求描述，自动生成对应的测试用例。

## 使用方式

### 基本命令

```bash
# 从函数/代码生成测试
/testcase --code "function add(a, b) { return a + b; }"

# 从需求描述生成测试
/testcase --desc "用户登录功能，需要验证用户名密码正确和错误情况"

# 指定测试框架
/testcase --code "..." --framework pytest

# 指定测试文件路径
/testcase --code "..." --output /path/to/test_file.py
```

## 支持的框架

| 框架 | 语言 | 参数值 |
|------|------|--------|
| JUnit | Java | junit, java, junit5 |
| Pytest | Python | pytest, python |
| Jest | JavaScript | jest, javascript, js |
| Go testing | Go | go, golang |
| unittest | Python | unittest |

## 输出格式

生成的测试用例包含：
- ✅ 正常的功能测试
- ✅ 边界条件测试
- ✅ 异常情况测试
- ✅ 注释说明

## 示例

**输入：**
```
/testcase --code "function divide(a, b) { return a / b; }" --framework pytest
```

**输出：**
```python
import pytest

def divide(a, b):
    """除法函数"""
    if b == 0:
        raise ValueError("Division by zero")
    return a / b

class TestDivide:
    """除法函数测试类"""
    
    def test_normal_division(self):
        """正常除法测试"""
        assert divide(10, 2) == 5
        assert divide(15, 3) == 5
        assert divide(20, 4) == 5
    
    def test_float_division(self):
        """浮点数除法"""
        assert divide(7, 2) == 3.5
        assert divide(1, 4) == 0.25
    
    def test_negative_numbers(self):
        """负数除法"""
        assert divide(-10, 2) == -5
        assert divide(10, -2) == -5
        assert divide(-10, -2) == 5
    
    def test_division_by_zero(self):
        """除零异常测试"""
        with pytest.raises(ValueError):
            divide(10, 0)
    
    def test_zero_dividend(self):
        """被除数为零"""
        assert divide(0, 5) == 0
```