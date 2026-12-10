"""对外接口：订单超时关闭批处理的探针实现。

评测口径（bench/probe.py, KIND="accuracy"）：
- 输入：{"values": [int, ...]}
- 输出：{"label": sum(values) % labels}，labels = 9
要求：确定性、不修改输入、低内存、可重复运行。
"""

_LABELS = 9


def prepare(items):
    """预处理钩子：当前工作负载无需预计算，保持无状态。"""
    return None


def process(batch, options=None):
    """对一批输入计算 label，保持顺序一一对应。"""
    if not batch:
        return []
    labels = _LABELS
    out = []
    append = out.append
    for item in batch:
        # 只读取输入，不做任何修改，保证 test_inputs_not_mutated 通过。
        append({"label": sum(item["values"]) % labels})
    return out


def reset():
    """清理运行状态：实现本身无状态，调用后行为不变。"""
    return None
