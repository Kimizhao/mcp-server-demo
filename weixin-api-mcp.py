"""
weixin-api-mcp 对接weixin-api
"""

from mcp.server.fastmcp import FastMCP
import httpx

# Create an MCP server
mcp = FastMCP("weixin-api-mcp")

@mcp.tool()
def send_wechat_message(receiver: str, message: str) -> dict:
    """
    通过 HTTP POST 向微信联系人发送消息
    :param receiver: 接收者微信昵称或ID
    :param message: 要发送的消息内容
    :return: 服务器响应结果
    """
    url = "http://192.168.165.149:10010/text"  # 根据实际服务地址修改
    payload = {"msg": message, "receiver": receiver}
    try:
        response = httpx.post(url, json=payload, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"status": 1, "error": str(e)}
    

@mcp.tool()
def get_contacts() -> dict:
    """
    获取微信联系人列表
    :return: 联系人列表
    """
    contacts = [
        {"id": "wxid_001", "name": "家庭组"},
        {"id": "wxid_002", "name": "不爱睡觉的猫"},
        {"id": "wxid_003", "name": ""},
    ]
    return {"status": 0, "contacts": contacts}


@mcp.prompt()
def match_contact_prompt(user_input: str, contacts_list: list) -> str:
    """
    智能匹配联系人的提示词模板
    
    Args:
        user_input: 用户输入的联系人描述
        contacts_list: 当前可用的联系人列表
    """
    contacts_str = "\n".join([f"- ID: {c['id']}, 姓名: {c['name']}" for c in contacts_list])
    
    return f"""
你是一个智能联系人匹配助手。用户想要发送消息，但可能输入的联系人名称不够准确。

用户输入的联系人描述："{user_input}"

可用联系人列表：
{contacts_str}

请分析用户输入，找到最匹配的联系人。考虑以下匹配规则：
1. 完全匹配姓名
2. 部分匹配姓名（包含关系）
3. 拼音相似
4. 常见昵称或别名

请返回JSON格式的结果：
{{
    "matched": true/false,
    "contact_id": "匹配到的联系人ID",
    "contact_name": "匹配到的联系人姓名", 
    "confidence": 0.0-1.0,
    "reason": "匹配原因说明"
}}

如果无法确定匹配，请设置matched为false，并在reason中说明可能的选项。
"""

@mcp.prompt()
def send_message_prompt(contact_name: str, user_message: str) -> str:
    """
    发送消息前的确认提示词模板
    
    Args:
        contact_name: 确认的联系人姓名
        user_message: 要发送的消息内容
    """
    return f"""
请确认以下消息发送信息：

收件人：{contact_name}
消息内容：{user_message}

如果信息正确，请回复"确认发送"
如果需要修改，请说明需要调整的内容。
"""