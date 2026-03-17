# 榴莲分拣系统接口文档

## 文档说明
- 基础域名：`http://你的服务器IP:端口`（如`http://127.0.0.1:8000`）
- 通用请求头：所有接口需携带`token`（商家登录后获取），格式：`Authorization: Bearer {token}`
- 通用响应格式：
  ```json
  {
    "code": 200, // 200-成功，400-参数错误，401-未登录/权限不足，500-服务器错误
    "message": "操作成功", // 提示信息
    "data": {} // 业务数据（可选）
  }

一、公共模块接口
1. 商家登录
接口路径：/api/public/login
请求方式：POST
是否需要登录：否
请求参数（JSON）：
表格
参数名	类型	必填	说明
phone	string	是	商家联系电话
password	string	是	密码（明文，后端加密验证）

2. 商家注册
接口路径：/api/public/register
请求方式：POST
是否需要登录：否
请求参数（JSON）：
表格
参数名	类型	必填	说明
merchant_name	string	是	商家名称
contact_name	string	是	联系人姓名
phone	string	是	联系电话（唯一）
password	string	是	密码（不少于 6 位）
address	string	否	商家地址
响应示例：
json
{
  "code": 200,
  "message": "注册成功，请登录",
  "data": null
}
3. 忘记密码（验证码重置）
接口路径：/api/public/forget-password
请求方式：POST
是否需要登录：否
请求参数（JSON）：
表格
参数名	类型	必填	说明
phone	string	是	商家联系电话
code	string	是	验证码（6 位）
new_pwd	string	是	新密码（不少于 6 位）
响应示例：
json
{
  "code": 200,
  "message": "密码重置成功",
  "data": null
}
4. 获取验证码
接口路径：/api/public/get-code
请求方式：GET
是否需要登录：否
请求参数（URL）：
表格
参数名	类型	必填	说明
phone	string	是	商家联系电话
响应示例：
json
{
  "code": 200,
  "message": "验证码已发送，有效期5分钟",
  "data": null
}
说明：验证码存储在 Redis，有效期 5 分钟，前端需做 60 秒倒计时限制。
二、商家管理模块
1. 获取商家信息
接口路径：/api/merchant/info
请求方式：GET
是否需要登录：是
请求参数：无（通过 token 解析商家 ID）
响应示例：
json
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "id": 1001,
    "merchant_name": "XX榴莲批发商行",
    "contact_name": "张三",
    "phone": "13800138000",
    "address": "广东省广州市XX市场",
    "package_type": "standard",
    "package_start": "2026-03-07 00:00:00",
    "package_end": "2027-03-07 00:00:00",
    "status": 1
  }
}
2. 修改商家信息
接口路径：/api/merchant/update
请求方式：POST
是否需要登录：是
请求参数（JSON）：
表格
参数名	类型	必填	说明
merchant_name	string	否	商家名称
contact_name	string	否	联系人姓名
address	string	否	商家地址
响应示例：
json
{
  "code": 200,
  "message": "修改成功",
  "data": null
}
3. 修改密码
接口路径：/api/merchant/change-pwd
请求方式：POST
是否需要登录：是
请求参数（JSON）：
表格
参数名	类型	必填	说明
old_pwd	string	是	旧密码
new_pwd	string	是	新密码（不少于 6 位）
响应示例：
json
{
  "code": 200,
  "message": "密码修改成功",
  "data": null
}
三、榴莲数据模块
1. 手动录入榴莲数据
接口路径：/api/durian/add
请求方式：POST
是否需要登录：是
请求参数（JSON）：
表格
参数名	类型	必填	说明
id	string	是	榴莲编号（如 LN20260307001）
weight	decimal	是	重量（kg，如 3.50）
grade	string	是	等级（A 级 / B 级 / C 级）
origin	string	是	产地
led_ip	string	否	指示灯模块 IP
led_port	string	否	指示灯端口 / 编号
ext_info	json	否	扩展信息
响应示例：
json
{
  "code": 200,
  "message": "录入成功",
  "data": null
}
2. 批量上传榴莲数据
接口路径：/api/durian/batch-upload
请求方式：POST
是否需要登录：是
请求参数（FormData）：
表格
参数名	类型	必填	说明
file	file	是	Excel 文件（需按模板）
响应示例：
json
{
  "code": 200,
  "message": "上传成功",
  "data": {
    "total": 100,
    "success": 98,
    "fail": 2,
    "fail_msg": ["LN20260307005：编号重复", "LN20260307088：重量格式错误"]
  }
}
说明：前端需提供 Excel 模板下载接口，模板包含 “榴莲编号、重量、等级、产地、指示灯 IP、指示灯端口” 列。
3. 下载 Excel 模板
接口路径：/api/durian/download-template
请求方式：GET
是否需要登录：是
请求参数：无
响应：直接返回 Excel 文件流，前端触发下载。
4. 查询榴莲数据
接口路径：/api/durian/list
请求方式：GET
是否需要登录：是
请求参数（URL）：
表格
参数名	类型	必填	说明
page	int	是	页码（从 1 开始）
size	int	是	每页条数（如 20）
is_packed	int	否	是否装箱：0 - 未装箱，1 - 已装箱
grade	string	否	等级
origin	string	否	产地
start_time	string	否	上传开始时间（yyyy-MM-dd）
end_time	string	否	上传结束时间（yyyy-MM-dd）
响应示例：
json
{
  "code": 200,
  "message": "查询成功",
  "data": {
    "total": 500,
    "list": [
      {
        "id": "LN20260307001",
        "weight": 3.50,
        "grade": "A级",
        "origin": "泰国金枕",
        "led_ip": "192.168.1.100",
        "led_port": "001",
        "is_packed": 0,
        "is_led_on": 0,
        "upload_time": "2026-03-07 10:00:00"
      }
    ]
  }
}
5. 修改榴莲数据
接口路径：/api/durian/update
请求方式：POST
是否需要登录：是
请求参数（JSON）：
表格
参数名	类型	必填	说明
id	string	是	榴莲编号
weight	decimal	否	重量
grade	string	否	等级
origin	string	否	产地
led_ip	string	否	指示灯模块 IP
led_port	string	否	指示灯端口 / 编号
响应示例：
json
{
  "code": 200,
  "message": "修改成功",
  "data": null
}
6. 删除榴莲数据
接口路径：/api/durian/delete
请求方式：POST
是否需要登录：是
请求参数（JSON）：
表格
参数名	类型	必填	说明
ids	array	是	榴莲编号列表（如 ["LN20260307001","LN20260307002"]）
响应示例：
json
{
  "code": 200,
  "message": "删除成功",
  "data": null
}
7. 导出榴莲数据
接口路径：/api/durian/export
请求方式：GET
是否需要登录：是
请求参数（URL）：同 “查询榴莲数据” 参数
响应：返回 Excel 文件流，前端触发下载。
四、装箱匹配模块
1. 装箱匹配并点亮指示灯
接口路径：/api/packing/match
请求方式：POST
是否需要登录：是
请求参数（JSON）：
表格
参数名	类型	必填	说明
box_count	int	否	每箱数量（默认 6）
grade	string	否	等级筛选（如 A 级）
origin	string	否	产地筛选
match_rule	string	否	匹配规则（如 “重量均匀”）
响应示例：
json
{
  "code": 200,
  "message": "匹配成功，指示灯已点亮",
  "data": {
    "packing_id": "PK20260307001",
    "box_list": [
      {
        "box_id": "BOXPK2026030700101",
        "durian_ids": ["LN20260307001","LN20260307002","LN20260307003","LN20260307004","LN20260307005","LN20260307006"],
        "box_weight": 21.50,
        "success_led": 6,
        "fail_led": 0
      }
    ]
  }
}
2. 手动调整装箱明细
接口路径：/api/packing/adjust
请求方式：POST
是否需要登录：是
请求参数（JSON）：
表格
参数名	类型	必填	说明
packing_id	string	是	装箱单编号
box_id	string	是	箱子编号
durian_id	string	是	榴莲编号
operation	string	是	操作类型：add - 添加，remove - 移除，move - 移动
target_box	string	否	目标箱子编号（operation=move 时必填）
响应示例：
json
{
  "code": 200,
  "message": "调整成功",
  "data": null
}
3. 完成装箱（熄灭指示灯）
接口路径：/api/packing/complete
请求方式：POST
是否需要登录：是
请求参数（JSON）：
表格
参数名	类型	必填	说明
packing_id	string	是	装箱单编号
box_id	string	否	箱子编号（不传则完成整单）
响应示例：
json
{
  "code": 200,
  "message": "装箱完成，指示灯已熄灭",
  "data": null
}
4. 查询装箱单列表
接口路径：/api/packing/list
请求方式：GET
是否需要登录：是
请求参数（URL）：
表格
参数名	类型	必填	说明
page	int	是	页码
size	int	是	每页条数
status	int	否	装箱单状态：0 - 待装箱，1 - 装箱中，2 - 已完成
start_time	string	否	创建开始时间
end_time	string	否	创建结束时间
响应示例：
json
{
  "code": 200,
  "message": "查询成功",
  "data": {
    "total": 50,
    "list": [
      {
        "id": "PK20260307001",
        "box_count": 6,
        "box_number": 10,
        "total_weight": 215.00,
        "status": 2,
        "create_time": "2026-03-07 10:00:00",
        "complete_time": "2026-03-07 11:00:00"
      }
    ]
  }
}
5. 查询装箱明细
接口路径：/api/packing/detail
请求方式：GET
是否需要登录：是
请求参数（URL）：
表格
参数名	类型	必填	说明
packing_id	string	是	装箱单编号
box_id	string	否	箱子编号（不传则返回所有箱）
响应示例：
json
{
  "code": 200,
  "message": "查询成功",
  "data": [
    {
      "box_id": "BOXPK2026030700101",
      "durian_list": [
        {
          "id": "LN20260307001",
          "weight": 3.50,
          "grade": "A级",
          "origin": "泰国金枕"
        }
      ],
      "box_weight": 21.50,
      "status": 2,
      "complete_time": "2026-03-07 10:30:00"
    }
  ]
}
6. 打印装箱单
接口路径：/api/packing/print
请求方式：GET
是否需要登录：是
请求参数（URL）：
表格
参数名	类型	必填	说明
packing_id	string	是	装箱单编号
响应：返回 PDF/HTML 格式的装箱单，前端适配打印样式。
五、硬件控制模块
1. 手动控制指示灯
接口路径：/api/hardware/control-led
请求方式：POST
是否需要登录：是
请求参数（JSON）：
表格
参数名	类型	必填	说明
durian_id	string	是	榴莲编号
status	int	是	状态：1 - 亮灯，0 - 熄灯
响应示例：
json
{
  "code": 200,
  "message": "操作成功",
  "data": null
}
2. 查询硬件控制日志
接口路径：/api/hardware/log
请求方式：GET
是否需要登录：是
请求参数（URL）：
表格
参数名	类型	必填	说明
page	int	是	页码
size	int	是	每页条数
durian_id	string	否	榴莲编号
operation	string	否	操作类型：on/off
status	int	否	操作结果：0 - 失败，1 - 成功
start_time	string	否	操作开始时间
end_time	string	否	操作结束时间
响应示例：
json
{
  "code": 200,
  "message": "查询成功",
  "data": {
    "total": 100,
    "list": [
      {
        "id": 1,
        "durian_id": "LN20260307001",
        "led_ip": "192.168.1.100",
        "led_port": "001",
        "operation": "on",
        "status": 1,
        "create_time": "2026-03-07 10:00:00"
      }
    ]
  }
}
六、订单续费模块
1. 创建续费订单
接口路径：/api/order/create
请求方式：POST
是否需要登录：是
请求参数（JSON）：
表格
参数名	类型	必填	说明
package_type	string	是	套餐类型：basic/standard/premium
响应示例：
json
{
  "code": 200,
  "message": "订单创建成功",
  "data": {
    "order_id": "OD20260307001",
    "amount": 999.00,
    "expire_time": "2026-03-07 11:00:00"
  }
}
2. 订单支付回调
接口路径：/api/order/pay-callback
请求方式：POST
是否需要登录：否
请求参数（JSON）：由支付平台（微信 / 支付宝）回调传递，包含订单号、支付金额、支付状态等。
响应示例：
json
{
  "code": 200,
  "message": "success"
}
说明：回调成功后，需更新订单状态为 “已支付”，并延长商家套餐到期时间。
3. 查询订单列表
接口路径：/api/order/list
请求方式：GET
是否需要登录：是
请求参数（URL）：
表格
参数名	类型	必填	说明
page	int	是	页码
size	int	是	每页条数
status	int	否	订单状态：0 - 待支付，1 - 已支付，2 - 已取消
start_time	string	否	创建开始时间
end_time	string	否	创建结束时间
响应示例：
json
{
  "code": 200,
  "message": "查询成功",
  "data": {
    "total": 10,
    "list": [
      {
        "id": "OD20260307001",
        "package_type": "standard",
        "amount": 999.00,
        "pay_type": "wechat",
        "status": 1,
        "pay_time": "2026-03-07 10:30:00"
      }
    ]
  }
}
4. 取消订单
接口路径：/api/order/cancel
请求方式：POST
是否需要登录：是
请求参数（JSON）：
表格
参数名	类型	必填	说明
order_id	string	是	订单编号
响应示例：
json
{
  "code": 200,
  "message": "订单已取消",
  "data": null
}
七、系统日志模块
1. 查询系统操作日志
接口路径：/api/system/log
请求方式：GET
是否需要登录：是
请求参数（URL）：
表格
参数名	类型	必填	说明
page	int	是	页码
size	int	是	每页条数
operation	string	否	操作类型：upload/match/pack/renew
start_time	string	否	操作开始时间
end_time	string	否	操作结束时间
响应示例：
{
  "code": 200,
  "message": "查询成功",
  "data": {
    "total": 200,
    "list": [
      {
        "id": 1,
        "operator": "张三",
        "operation": "upload",
        "content": "批量上传榴莲数据100条",
        "ip": "192.168.1.101",
        "create_time": "2026-03-07 09:00:00"
      }
    ]
  }
}