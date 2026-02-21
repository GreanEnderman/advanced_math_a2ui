"""
快速测试 Gemini API 连接（带超时控制）
"""
import os
import sys
from dotenv import load_dotenv
import asyncio

# 设置输出编码为 UTF-8
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# 加载环境变量
load_dotenv()

async def test_gemini_with_timeout():
    """测试 Gemini API（带超时）"""
    try:
        import google.generativeai as genai

        # 获取 API Key
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("[ERROR] 未找到 GEMINI_API_KEY")
            return False

        print(f"[OK] API Key: {api_key[:10]}...{api_key[-4:]}")

        # 配置 API
        genai.configure(api_key=api_key)

        # 使用默认模型
        model_name = "gemini-2.0-flash-exp"
        print(f"[OK] 模型: {model_name}")

        model = genai.GenerativeModel(model_name)

        print("\n[INFO] 发送测试请求（10秒超时）...")

        # 使用 asyncio.wait_for 添加超时
        response = await asyncio.wait_for(
            asyncio.to_thread(
                model.generate_content,
                "Hello",
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    max_output_tokens=50,
                )
            ),
            timeout=10.0
        )

        if response.text:
            print(f"[SUCCESS] API 连接成功!")
            print(f"[SUCCESS] 响应: {response.text[:100]}")
            return True
        else:
            print("[ERROR] 空响应")
            return False

    except asyncio.TimeoutError:
        print("[ERROR] 请求超时（10秒）- API 可能无法访问或网络问题")
        return False
    except ImportError:
        print("[ERROR] 未安装 google-generativeai")
        return False
    except Exception as e:
        print(f"[ERROR] {type(e).__name__}: {str(e)}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("Gemini API 快速测试")
    print("=" * 50)

    success = asyncio.run(test_gemini_with_timeout())

    print("\n" + "=" * 50)
    if success:
        print("[RESULT] 测试通过")
    else:
        print("[RESULT] 测试失败")
    print("=" * 50)
