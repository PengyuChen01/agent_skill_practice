import anthropic
from dotenv import load_dotenv
import base64

load_dotenv()
client = anthropic.Anthropic()

messages = [
    {
        "role": "user",
        "content": "Create a quarterly sales tracking spreadsheet with sample data",
    }
]

response = client.beta.messages.create(
    model="claude-opus-4-6",
    max_tokens=16000,
    betas=["code-execution-2025-08-25", "skills-2025-10-02"],
    container={"skills": [{"type": "anthropic", "skill_id": "xlsx", "version": "latest"}]},
    messages=messages,
    tools=[{"type": "code_execution_20250825", "name": "code_execution"}],
)

while response.stop_reason != "end_turn":
    print(f"stop_reason: {response.stop_reason}")
    messages.append({"role": "assistant", "content": response.content})
    messages.append({"role": "user", "content": "Continue"})
    response = client.beta.messages.create(
        model="claude-opus-4-6",
        max_tokens=16000,
        betas=["code-execution-2025-08-25", "skills-2025-10-02"],
        container={"id": response.container.id},
        messages=messages,
        tools=[{"type": "code_execution_20250825", "name": "code_execution"}],
    )

print("✅ 完成！现在下载文件...")
container_id = response.container.id  # 保存 container id

# 新对话，只发一条消息，不带历史
response2 = client.beta.messages.create(
    model="claude-opus-4-6",
    max_tokens=16000,
    betas=["code-execution-2025-08-25", "skills-2025-10-02"],
    container={"id": container_id},
    messages=[
        {
            "role": "user",
            "content": "Find the xlsx file you created. Print ONLY the base64 encoded content using: import base64, glob; files=glob.glob('/tmp/**/*.xlsx', recursive=True)+glob.glob('*.xlsx'); print(base64.b64encode(open(files[0],'rb').read()).decode())"
        }
    ],
    tools=[{"type": "code_execution_20250825", "name": "code_execution"}],
)

# 解析并保存
for block in response2.content:
    if block.type == "bash_code_execution_tool_result":
        for item in block.content:
            if hasattr(item, 'text') and len(item.text) > 200:
                try:
                    with open("output.xlsx", "wb") as f:
                        f.write(base64.b64decode(item.text.strip()))
                    print("✅ output.xlsx 已保存！")
                except Exception as e:
                    print(f"保存失败: {e}")
                    print(f"内容预览: {item.text[:100]}")


