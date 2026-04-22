# Bilibili BV号和AV号互转工具,支持BV号转AV号和AV号转BV号

import sys
import tkinter as tk
from tkinter import ttk, messagebox

# 语言字典
LANGS = {
    'zh': {
        'title': 'Bilibili BV号和AV号互转工具',
        'input_label': '输入BV号或AV号：',
        'convert_button': '转换',
        'result_label': '转换结果：',
        'copy_button': '复制结果',
        'warning_empty': '请输入BV号或AV号',
        'info_copied': '转换结果已复制到剪贴板',
        'warning_no_result': '没有可复制的结果',
        'error_format': '输入格式错误，请检查输入的BV号或AV号',
        'error_bv_format': 'BV号格式错误，应为BV1开头',
        'error_bv_invalid': 'BV号格式错误，包含无效字符',
        'error_av_format': 'AV号格式错误，数字部分应为整数',
        'error_digit_format': '输入格式错误，数字部分应为整数'
    },
    'en': {
        'title': 'Bilibili BV/AV Converter',
        'input_label': 'Enter BV or AV number:',
        'convert_button': 'Convert',
        'result_label': 'Conversion result:',
        'copy_button': 'Copy result',
        'warning_empty': 'Please enter BV or AV number',
        'info_copied': 'Conversion result copied to clipboard',
        'warning_no_result': 'No result to copy',
        'error_format': 'Input format error, please check BV or AV number',
        'error_bv_format': 'BV format error, should start with BV1',
        'error_bv_invalid': 'BV format error, contains invalid characters',
        'error_av_format': 'AV format error, number part should be integer',
        'error_digit_format': 'Input format error, number part should be integer'
    }
}

# 当前语言
current_lang = 'zh'

# 全局变量声明
root = None
input_entry = None
result_var = None
input_label = None
convert_button = None
result_label = None
copy_button = None
lang_button = None


def get_text(key):
    """
    获取对应语言的文本
    :param key: 文本键
    :return: 对应语言的文本
    """
    return LANGS[current_lang][key]


XOR_CODE = 23442827791579
MASK_CODE = 2251799813685247
MAX_AID = 1 << 51
ALPHABET = "FcwAPNKTMug3GV5Lj7EJnHpWsx4tb8haYeviqBz6rkCy12mUSDQX9RdoZf"
ENCODE_MAP = 8, 7, 0, 5, 1, 3, 2, 4, 6
DECODE_MAP = tuple(reversed(ENCODE_MAP))

BASE = len(ALPHABET)
PREFIX = "BV1"
PREFIX_LEN = len(PREFIX)
CODE_LEN = len(ENCODE_MAP)


def av2bv(aid: int) -> str:
    """
    AV号转BV号
    :param aid: AV号数字部分
    :return: BV号
    """
    bvid = [""] * 9
    tmp = (MAX_AID | aid) ^ XOR_CODE
    for i in range(CODE_LEN):
        bvid[ENCODE_MAP[i]] = ALPHABET[tmp % BASE]
        tmp //= BASE
    return PREFIX + "".join(bvid)


def bv2av(bvid: str) -> int:
    """
    BV号转AV号
    :param bvid: BV号
    :return: AV号数字部分
    """
    assert bvid[:3] == PREFIX

    bvid = bvid[3:]
    tmp = 0
    for i in range(CODE_LEN):
        idx = ALPHABET.index(bvid[DECODE_MAP[i]])
        tmp = tmp * BASE + idx
    return (tmp & MASK_CODE) ^ XOR_CODE


def convert():
    """
    转换按钮点击事件处理
    """
    user_input = input_entry.get().strip()
    if not user_input:
        messagebox.showwarning("Warning" if current_lang ==
                               'en' else "警告", get_text('warning_empty'))
        return

    result = get_text('error_format')
    if user_input[:2].lower() == "bv":
        try:
            result = "av" + str(bv2av(user_input))
        except AssertionError:
            result = get_text('error_bv_format')
        except ValueError:
            result = get_text('error_bv_invalid')
    elif user_input[:2].lower() == "av":
        try:
            aid = int(user_input[2:])
            result = av2bv(aid)
        except ValueError:
            result = get_text('error_av_format')
    elif user_input.isdigit():
        try:
            aid = int(user_input)
            result = av2bv(aid)
        except ValueError:
            result = get_text('error_digit_format')
    else:
        result = get_text('error_format')

    result_var.set(result)


def copy_result():
    """
    复制结果到剪贴板
    """
    result = result_var.get()
    if result and result != get_text('error_format'):
        root.clipboard_clear()
        root.clipboard_append(result)
        messagebox.showinfo("Info" if current_lang ==
                            'en' else "提示", get_text('info_copied'))
    else:
        messagebox.showwarning("Warning" if current_lang ==
                               'en' else "警告", get_text('warning_no_result'))


def switch_language():
    """
    切换语言
    """
    global current_lang
    current_lang = 'en' if current_lang == 'zh' else 'zh'
    update_gui_text()


def update_gui_text():
    # 更新GUI文本

    if root:
        root.title(get_text('title'))
    if input_label:
        input_label.config(text=get_text('input_label'))
    if convert_button:
        convert_button.config(text=get_text('convert_button'))
    if result_label:
        result_label.config(text=get_text('result_label'))
    if copy_button:
        copy_button.config(text=get_text('copy_button'))
    if lang_button:
        lang_button.config(text="中文/English")


def create_gui():

    # 创建GUI界面
    global root, input_entry, result_var, input_label, convert_button, result_label, copy_button, lang_button

    root = tk.Tk()
    root.title(get_text('title'))
    root.geometry("400x250")
    root.resizable(True, True)

    # 设置图标（可选）
    try:
        # 这里可以添加图标路径
        pass
    except:
        pass

    # 创建主框架
    main_frame = ttk.Frame(root, padding="20")
    main_frame.pack(fill=tk.BOTH, expand=True)

    # 语言选择按钮
    lang_button = ttk.Button(
        main_frame, text="中文/English", command=switch_language)
    lang_button.pack(anchor=tk.E, pady=(0, 10))

    # 输入标签和输入框
    input_label = ttk.Label(main_frame, text=get_text('input_label'))
    input_label.pack(anchor=tk.W, pady=(0, 5))

    input_entry = ttk.Entry(main_frame, width=30)
    input_entry.pack(fill=tk.X, pady=(0, 10))
    input_entry.focus()

    # 转换按钮
    convert_button = ttk.Button(main_frame, text=get_text(
        'convert_button'), command=convert)
    convert_button.pack(fill=tk.X, pady=(0, 10))

    # 结果标签和结果显示
    result_label = ttk.Label(main_frame, text=get_text('result_label'))
    result_label.pack(anchor=tk.W, pady=(0, 5))

    result_var = tk.StringVar()
    result_entry = ttk.Entry(
        main_frame, textvariable=result_var, width=30, state="readonly")
    result_entry.pack(fill=tk.X, pady=(0, 10))

    # 复制按钮
    copy_button = ttk.Button(main_frame, text=get_text(
        'copy_button'), command=copy_result)
    copy_button.pack(fill=tk.X)

    # 绑定回车键
    root.bind('<Return>', lambda event: convert())

    # 启动主循环
    root.mainloop()


def main():
    """
    主函数，处理命令行参数和启动GUI
    """
    if len(sys.argv) < 2:
        # 无命令行参数时，启动GUI
        create_gui()
    else:
        # 处理命令行参数
        original = sys.argv[1].strip()
        result = get_text('error_format')

        if original[:2].lower() == "bv":
            try:
                result = "av" + str(bv2av(original))
            except AssertionError:
                result = get_text('error_bv_format')
            except ValueError:
                result = get_text('error_bv_invalid')
        elif original[:2].lower() == "av":
            try:
                aid = int(original[2:])
                result = av2bv(aid)
            except ValueError:
                result = get_text('error_av_format')
        elif original.isdigit():
            try:
                aid = int(original)
                result = av2bv(aid)
            except ValueError:
                result = get_text('error_digit_format')
        else:
            result = get_text('error_format')

        print(result)


if __name__ == "__main__":
    main()
