"""
测试 Gemini API 连接
"""
import os
import sys
from dotenv import load_dotenv

# 设置输出编码为 UTF-8
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# 加载环境变量
load_dotenv()

def test_gemini_api():
    """测试 Gemini API 是否可以正常访问"""
    try:
        import google.generativeai as genai

        # 获取 API Key
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("[ERROR] 未找到 GEMINI_API_KEY 环境变量")
            return False

        print(f"[OK] API Key 已加载: {api_key[:10]}...{api_key[-4:]}")

        # 配置 API
        genai.configure(api_key=api_key)

        # 获取模型
        model_name = os.getenv("LLM_MODEL", "gemini-2.0-flash-exp")
        print(f"[OK] 使用模型: {model_name}")

        model = genai.GenerativeModel(model_name)

        # 发送测试请求
        print("\n正在发送测试请求...")
        response = model.generate_content(
            "请用一句话回复：你好",
            generation_config=genai.types.GenerationConfig(
                temperature=0.7,
                max_output_tokens=100,
            )
        )

        # 检查响应
        if response.text:
            print(f"[OK] API 连接成功!")
            print(f"[OK] 响应内容: {response.text}")
            return True
        else:
            print("[ERROR] API 返回了空响应")
            return False

    except ImportError:
        print("[ERROR] 未安装 google-generativeai 库")
        print("请运行: pip install google-generativeai")
        return False
    except Exception as e:
        print(f"[ERROR] API 连接失败: {type(e).__name__}")
        print(f"错误详情: {str(e)}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("Gemini API 连接测试")
    print("=" * 50)

    success = test_gemini_api()

    print("\n" + "=" * 50)
    if success:
        print("[SUCCESS] 测试通过 - Gemini API 可以正常访问")
    else:
        print("[FAILED] 测试失败 - Gemini API 无法访问")
    print("=" * 50)
