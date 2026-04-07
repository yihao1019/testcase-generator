#!/usr/bin/env python3
"""
Testcase Generator - 根据代码或描述生成测试用例
"""
import json
import sys
import re

def generate_testcase(code: str, framework: str = "pytest", test_type: str = "unit") -> str:
    """生成测试用例"""
    
    # 检测语言
    lang = detect_language(code)
    
    if framework == "auto":
        framework = get_default_framework(lang)
    
    # 根据不同框架生成测试
    if framework in ["pytest", "python", "unittest"]:
        return generate_python_test(code, lang, test_type)
    elif framework in ["jest", "javascript", "js"]:
        return generate_js_test(code, lang, test_type)
    elif framework in ["junit", "java"]:
        return generate_java_test(code, lang, test_type)
    elif framework in ["go", "golang"]:
        return generate_go_test(code, lang, test_type)
    else:
        return generate_python_test(code, lang, test_type)

def detect_language(code: str) -> str:
    """检测代码语言"""
    if "function" in code or "=>" in code or "const " in code or "let " in code or "var " in code:
        return "javascript"
    elif "def " in code or "import " in code and "from " in code:
        return "python"
    elif "public " in code or "private " in code or "class " in code:
        return "java"
    elif "func " in code and "package " in code:
        return "go"
    return "python"

def get_default_framework(lang: str) -> str:
    """获取默认框架"""
    mapping = {
        "javascript": "jest",
        "python": "pytest",
        "java": "junit",
        "go": "go"
    }
    return mapping.get(lang, "pytest")

def extract_function_name(code: str) -> str:
    """提取函数名"""
    # Python
    match = re.search(r'def\s+(\w+)', code)
    if match:
        return match.group(1)
    # JavaScript
    match = re.search(r'function\s+(\w+)', code)
    if match:
        return match.group(1)
    # ES6
    match = re.search(r'const\s+(\w+)\s*=', code)
    if match:
        return match.group(1)
    # Go
    match = re.search(r'func\s+(\w+)', code)
    if match:
        return match.group(1)
    return "function"

def generate_python_test(code: str, lang: str, test_type: str) -> str:
    """生成 Python 测试"""
    func_name = extract_function_name(code)
    
    template = f'''"""自动生成的测试用例"""
import pytest


# ===== 原始代码 =====
{code}


# ===== 测试用例 =====
class Test{func_name.upper()}:
    """{func_name} 函数的测试类"""
    
    def test_normal_case(self):
        """正常输入测试"""
        # TODO: 添加正常输入的测试用例
        pass
    
    def test_edge_cases(self):
        """边界条件测试"""
        # TODO: 添加边界条件测试
        pass
    
    def test_error_cases(self):
        """异常情况测试"""
        # TODO: 添加异常情况测试
        pass


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
'''
    return template

def generate_js_test(code: str, lang: str, test_type: str) -> str:
    """生成 JavaScript 测试"""
    func_name = extract_function_name(code)
    
    template = f'''// 自动生成的测试用例
const {func_name} = require('./{func_name}');

// ===== 测试用例 =====
describe('{func_name}', () => {{
    test('正常输入', () => {{
        // TODO: 添加正常输入测试
    }});
    
    test('边界条件', () => {{
        // TODO: 添加边界条件测试
    }});
    
    test('异常情况', () => {{
        // TODO: 添加异常情况测试
    }});
}});
'''
    return template

def generate_java_test(code: str, lang: str, test_type: str) -> str:
    """生成 Java 测试"""
    func_name = extract_function_name(code)
    
    template = f'''import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

/**
 * {func_name} 的测试类
 */
public class {func_name}Test {{

    @Test
    public void testNormalCase() {{
        // TODO: 添加正常输入测试
    }}
    
    @Test
    public void testEdgeCases() {{
        // TODO: 添加边界条件测试
    }}
    
    @Test
    public void testErrorCases() {{
        // TODO: 添加异常情况测试
    }}
}}
'''
    return template

def generate_go_test(code: str, lang: str, test_type: str) -> str:
    """生成 Go 测试"""
    func_name = extract_function_name(code)
    
    template = f'''package main

import "testing"

// ===== 测试用例 =====
func Test{func_name}(t *testing.T) {{
    // TODO: 添加测试用例
}}

func Test{func_name}Normal(t *testing.T) {{
    // 正常输入测试
}}

func Test{func_name}Edge(t *testing.T) {{
    // 边界条件测试
}}

func Test{func_name}Error(t *testing.T) {{
    // 异常情况测试
}}
'''
    return template

def main():
    """主函数"""
    try:
        # 读取输入
        if len(sys.argv) > 1:
            input_data = json.loads(sys.argv[1])
        else:
            # 从 stdin 读取
            input_data = json.load(sys.stdin)
        
        code = input_data.get("code", "")
        framework = input_data.get("framework", "pytest")
        test_type = input_data.get("type", "unit")
        
        result = generate_testcase(code, framework, test_type)
        
        print(json.dumps({
            "success": True,
            "testcode": result,
            "framework": framework
        }))
        
    except Exception as e:
        print(json.dumps({
            "success": False,
            "error": str(e)
        }))

if __name__ == "__main__":
    main()