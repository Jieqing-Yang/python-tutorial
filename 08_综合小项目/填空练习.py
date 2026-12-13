"""
第8章练习：电商数据处理脚本
目标：读取模拟销售数据 -> 统计 -> 按品类筛选 -> 保存报告
说明：本章刻意减少模板，请先自己思考再补全 TODO。
自检计分：基础题每题1分，进阶题每题2分；本章满分7分。
"""

# ========== 第0步：准备数据文件路径 ==========
data_file = "mock_sales_data.txt"
report_file = "sales_report.txt"


# ========== 第1步（基础1分）：读取并解析销售数据 ==========
def load_sales_data(file_path):
    """
    读取销售数据文件，返回 records（列表，元素为字典）
    每个字典建议包含键：order_id, category, product, quantity, price
    """
    records = []

    # TODO 1: 用 with open(..., "r", encoding="utf-8") 打开文件
    # TODO 2: 循环读取每一行，strip 后跳过空行
    # TODO 3: 用 split(",") 拆分字段，并检查字段数是否为 5
    # TODO 4: 把 quantity 转 int，price 转 float（可用 try/except）
    # TODO 5: 组装成字典追加到 records

    return records


# ========== 第2步（基础1分）：计算总体统计 ==========
def calc_totals(records):
    """
    返回：
    - order_count: 订单条数
    - total_amount: 总销售额
    - avg_amount: 平均订单额
    """
    order_count = 0
    total_amount = 0.0

    # TODO 6: 用循环遍历 records
    # TODO 7: 每条记录小计 = quantity * price
    # TODO 8: 累计订单数与总销售额

    # TODO 9: 计算平均订单额（注意除零问题）
    avg_amount = 0.0

    return order_count, total_amount, avg_amount


# ========== 第3步（基础1分）：按品类筛选 ==========
def filter_by_category(records, target_category):
    """
    如果 target_category 为空字符串，返回全部 records。
    否则仅返回 category 等于 target_category 的记录。
    """
    filtered = []

    # TODO 10: 处理 target_category 为空的情况
    # TODO 11: 循环判断 record["category"] 是否匹配

    return filtered


# ========== 第4步（进阶2分）：生成报告文本 ==========
def build_report(all_records, selected_records, category):
    all_count, all_total, all_avg = calc_totals(all_records)
    sel_count, sel_total, sel_avg = calc_totals(selected_records)

    lines = []
    lines.append("电商销售数据报告")
    lines.append("=" * 24)
    lines.append(f"总订单数：{all_count}")
    lines.append(f"总销售额：{all_total:.2f}")
    lines.append(f"平均订单额：{all_avg:.2f}")
    lines.append("-" * 24)

    # TODO 12: 根据 category 是否为空，写出“筛选条件”行
    # TODO 13: 追加筛选结果统计（sel_count / sel_total / sel_avg）

    lines.append("-" * 24)
    lines.append("筛选结果明细（订单号, 品类, 商品, 数量, 单价, 小计）：")

    # TODO 14: 遍历 selected_records，拼接每条明细行

    return "\n".join(lines)


# ========== 第5步（进阶2分）：保存报告 ==========
def save_report(file_path, content):
    # TODO 15: 以写入模式 + utf-8 编码保存 content 到 file_path
    pass


# ========== 主流程 ==========
def main():
    # TODO 16: 调用 load_sales_data 读取全部数据
    all_records = []

    # TODO 17: 让用户输入想筛选的品类（可输入空字符串表示不过滤）
    category = ""

    # TODO 18: 调用 filter_by_category 得到 selected_records
    selected_records = []

    # TODO 19: 调用 build_report 生成报告文本
    report_text = ""

    # TODO 20: 打印报告，并调用 save_report 保存到 report_file


if __name__ == "__main__":
    main()
