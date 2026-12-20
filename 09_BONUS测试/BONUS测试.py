"""
BONUS 综合测试：个人学习记录与统计

请阅读同目录的“测试说明.md”，独立完成下列函数和主流程。
评分：独立 20 分，不计入前 8 章的章节满分。
数据格式：日期,主题,分钟数（每行一条，使用 UTF-8 编码）
"""

data_file = "study_log.txt"
report_file = "study_report.txt"


def load_records(file_path):
    """读取并解析有效记录；文件不存在时返回空列表。"""
    records = []

    # TODO：读取文件；跳过空行、字段数量错误或分钟数无效的行。

    return records


def collect_records(records):
    """循环接收新记录，空日期结束录入，返回合并后的记录列表。"""
    # TODO：收集日期、主题和分钟数，并检查主题与分钟数。
    # TODO：把有效记录整理成字典并加入 records。
    return records


def save_records(file_path, records):
    """将全部记录按测试说明中的格式保存。"""
    # TODO：使用 UTF-8 编码保存 records。
    pass


def make_summary(records):
    """返回记录数量、总分钟数、平均分钟数和最长记录。"""
    # TODO：遍历 records 进行统计，注意 records 为空的情况。
    summary = {}
    return summary


def filter_records(records, keyword):
    """按主题关键词筛选；关键词为空时返回全部记录。"""
    filtered = []

    # TODO：根据 keyword 筛选主题匹配的记录。

    return filtered


def build_report(records, filtered_records, keyword):
    """把总体统计和筛选结果整理成报告字符串。"""
    lines = []

    # TODO：加入统计信息、筛选条件及筛选记录；处理无匹配结果。

    return "\n".join(lines)


def save_report(file_path, report):
    """以 UTF-8 编码保存报告。"""
    # TODO：使用 with open(...) 写入报告。
    pass


def main():
    # TODO：读取历史记录、录入新记录并保存全部记录。
    # TODO：询问主题关键词，生成报告，打印并保存报告。
    pass


if __name__ == "__main__":
    main()
