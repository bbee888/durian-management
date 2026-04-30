from app.auth import create_access_token
import requests
import json

# 为用户ID 1生成token
user_id = 1
token = create_access_token(data={"sub": str(user_id)})
print(f"生成的token: {token}")

# 测试packing/match接口
url = "http://localhost:8000/api/packing/match"
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

# 测试大箱（5-7头装）
print("\n测试大箱（5-7头装）...")
data = {
    "batch_id": 1,  # 批次ID，根据实际情况修改
    "size_type": "large",
    "max_error": 1000  # 1kg以内的重量差异
}

print("请求数据:", json.dumps(data, indent=2))

response = requests.post(url, headers=headers, json=data)
print(f"状态码: {response.status_code}")
print(f"响应内容: {response.text}")

# 尝试解析JSON
if response.status_code == 200:
    try:
        result = response.json()
        print("\n解析后的JSON数据:")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        print(f"\n匹配成功，共生成 {result['data']['box_count']} 箱")
        print(f"总榴莲数: {result['data']['total_durians']}")
    except json.JSONDecodeError as e:
        print(f"\n解析JSON失败: {e}")

# 测试小箱（3-4头装）
print("\n\n测试小箱（3-4头装）...")
data = {
    "batch_id": 1,  # 批次ID，根据实际情况修改
    "size_type": "small",
    "max_error": 0  # 不计算误差差异
}

print("请求数据:", json.dumps(data, indent=2))

response = requests.post(url, headers=headers, json=data)
print(f"状态码: {response.status_code}")
print(f"响应内容: {response.text}")

# 尝试解析JSON
if response.status_code == 200:
    try:
        result = response.json()
        print("\n解析后的JSON数据:")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        print(f"\n匹配成功，共生成 {result['data']['box_count']} 箱")
        print(f"总榴莲数: {result['data']['total_durians']}")
    except json.JSONDecodeError as e:
        print(f"\n解析JSON失败: {e}")
