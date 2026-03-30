import tkinter as tk
from tkinter import messagebox
import math

# 全局变量
production_beat = 0.0

# 左侧计算
def calc_beat():
    global production_beat
    try:
        trans_beat = float(entry_beat.get())
        trans_time = float(entry_time.get())
        load_cap = float(entry_cap.get())

        hourly_vol = trans_beat / trans_time
        hourly_times = hourly_vol / load_cap
        production_beat = 60 / hourly_times

        label_beat_result.config(text=f"节拍：{production_beat:.2f} 分/次")
    except:
        messagebox.showerror("错误", "请输入有效数字")

# 右侧计算
def calc_agv():
    global production_beat
    try:
        if production_beat <= 0:
            messagebox.showwarning("提示", "请先生成左侧节拍")
            return

        mileage = float(entry_mileage.get())
        curve = float(entry_curve.get())
        t3 = float(entry_t3.get())
        t4 = float(entry_t4.get())

        T1 = mileage / 125
        T2 = curve * 1
        T5 = (T1 + T2) / 3 + 2
        T6 = T1 + T2 + t3 + t4 + T5
        agv_float = T6 / production_beat
        agv_int = math.ceil(agv_float)

        entry_agv_float.delete(0, tk.END)
        entry_agv_float.insert(0, f"{agv_float:.2f}")

        entry_agv_int.delete(0, tk.END)
        entry_agv_int.insert(0, f"{agv_int}")
    except:
        messagebox.showerror("错误", "请输入有效数字")

# ====================== 主界面 ======================
root = tk.Tk()
root.title("转运节拍 & AGV计算器")
root.geometry("1200x600")  # 加大窗口宽度
root.minsize(1000, 550)     # 设置最小宽度，防止用户缩得太小
root.resizable(True, True)   # 允许调整大小

# 创建主容器，使用grid布局让左右可以等比例缩放
main_frame = tk.Frame(root)
main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

# 配置列的权重，让左右框架可以等比例扩展
main_frame.grid_columnconfigure(0, weight=1, uniform="group")
main_frame.grid_columnconfigure(1, weight=1, uniform="group")
main_frame.grid_rowconfigure(0, weight=1)

# -------------------- 左侧 --------------------
frame_left = tk.Frame(main_frame, bd=2, relief=tk.GROOVE, bg="#f0f0f0")
frame_left.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

# 让左侧内部组件可以滚动/扩展
frame_left.grid_columnconfigure(0, weight=1)

# 左侧内容（使用grid布局，更易控制宽度）
# 标题
tk.Label(frame_left, text="节拍计算", font=("微软雅黑",16,"bold"), bg="#f0f0f0").grid(row=0, column=0, pady=(30,20))

# 日转运量
tk.Label(frame_left, text="日转运量", font=("微软雅黑",12), bg="#f0f0f0").grid(row=1, column=0, pady=5)
entry_beat = tk.Entry(frame_left, font=("微软雅黑",12))
entry_beat.grid(row=2, column=0, padx=40, pady=5, sticky="ew")

# 日转运时间
tk.Label(frame_left, text="日转运时间", font=("微软雅黑",12), bg="#f0f0f0").grid(row=3, column=0, pady=5)
entry_time = tk.Entry(frame_left, font=("微软雅黑",12))
entry_time.grid(row=4, column=0, padx=40, pady=5, sticky="ew")

# 装容量
tk.Label(frame_left, text="装容量", font=("微软雅黑",12), bg="#f0f0f0").grid(row=5, column=0, pady=5)
entry_cap = tk.Entry(frame_left, font=("微软雅黑",12))
entry_cap.grid(row=6, column=0, padx=40, pady=5, sticky="ew")

# 生成节拍按钮
tk.Button(frame_left, text="生成节拍", command=calc_beat, bg="#0099ff", fg="white", 
          font=("微软雅黑",12,"bold")).grid(row=7, column=0, pady=30)

# 结果显示
label_beat_result = tk.Label(frame_left, text="节拍：", font=("微软雅黑",14,"bold"), 
                             fg="green", bg="#f0f0f0")
label_beat_result.grid(row=8, column=0, pady=10)

# 让左侧框架内的组件可以扩展
frame_left.grid_rowconfigure(2, weight=1)
frame_left.grid_rowconfigure(4, weight=1)
frame_left.grid_rowconfigure(6, weight=1)

# -------------------- 右侧 --------------------
frame_right = tk.Frame(main_frame, bd=2, relief=tk.GROOVE, bg="#f0f0f0")
frame_right.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

# 让右侧内部组件可以滚动/扩展
frame_right.grid_columnconfigure(0, weight=1)

# 右侧标题
tk.Label(frame_right, text="AGV数量计算", font=("微软雅黑",16,"bold"), bg="#f0f0f0").grid(row=0, column=0, pady=(30,20))

# 往返里程
tk.Label(frame_right, text="往返里程（m）", font=("微软雅黑",12), bg="#f0f0f0").grid(row=1, column=0, pady=5)
entry_mileage = tk.Entry(frame_right, font=("微软雅黑",12))
entry_mileage.grid(row=2, column=0, padx=40, pady=5, sticky="ew")

# 弯道数量
tk.Label(frame_right, text="弯道数量", font=("微软雅黑",12), bg="#f0f0f0").grid(row=3, column=0, pady=5)
entry_curve = tk.Entry(frame_right, font=("微软雅黑",12))
entry_curve.grid(row=4, column=0, padx=40, pady=5, sticky="ew")

# 上料时间
tk.Label(frame_right, text="上料时间", font=("微软雅黑",12), bg="#f0f0f0").grid(row=5, column=0, pady=5)
entry_t3 = tk.Entry(frame_right, font=("微软雅黑",12))
entry_t3.grid(row=6, column=0, padx=40, pady=5, sticky="ew")

# 下料时间
tk.Label(frame_right, text="下料时间", font=("微软雅黑",12), bg="#f0f0f0").grid(row=7, column=0, pady=5)
entry_t4 = tk.Entry(frame_right, font=("微软雅黑",12))
entry_t4.grid(row=8, column=0, padx=40, pady=5, sticky="ew")

# 计算按钮
tk.Button(frame_right, text="计算AGV数量", command=calc_agv, bg="#ff6600", fg="white", 
          font=("微软雅黑",12,"bold")).grid(row=9, column=0, pady=20)

# ====================== 两个AGV框 ======================
frame_result = tk.Frame(frame_right, bg="#f0f0f0")
frame_result.grid(row=10, column=0, pady=20)

# 使用grid布局让结果显示在一行
tk.Label(frame_result, text="AGV小数:", font=("微软雅黑",12), bg="#f0f0f0").grid(row=0, column=0, padx=5)
entry_agv_float = tk.Entry(frame_result, width=12, font=("微软雅黑",12))
entry_agv_float.grid(row=0, column=1, padx=5)

tk.Label(frame_result, text="AGV取整:", font=("微软雅黑",12), bg="#f0f0f0").grid(row=0, column=2, padx=5)
entry_agv_int = tk.Entry(frame_result, width=12, font=("微软雅黑",12))
entry_agv_int.grid(row=0, column=3, padx=5)

# 让右侧框架内的组件可以扩展
for i in [2, 4, 6, 8]:
    frame_right.grid_rowconfigure(i, weight=1)

root.mainloop()