import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import random
import time
import threading

class SortingVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Sorting Algorithm Visualizer")
        self.root.geometry("1400x800")
        self.root.configure(bg='#0d1117')
        
        self.array = [30, 15, 45, 25, 60, 10, 35, 50, 20, 40]
        self.original_array = self.array.copy()
        self.speed = 50
        self.sorting = False
        self.colors = ['#ff6b6b', '#4ecdc4', '#45b7d1', '#96ceb4', '#feca57', '#ff9ff3', '#54a0ff', '#5f27cd', '#ff7675', '#74b9ff']
        
        self.code_snippets = self.load_code_snippets()
        self.complexity_data = self.load_complexity_data()
        self.setup_ui()
        self.draw_array()
    
    def setup_ui(self):
        # Main container
        main_frame = tk.Frame(self.root, bg='#0d1117')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left panel for visualization
        left_panel = tk.Frame(main_frame, bg='#0d1117')
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Control Frame with gradient-like styling
        control_frame = tk.Frame(left_panel, bg='#161b22', relief=tk.RAISED, bd=2)
        control_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Title
        title_frame = tk.Frame(control_frame, bg='#161b22')
        title_frame.pack(fill=tk.X, pady=10)
        tk.Label(title_frame, text="Algorithm Controls", bg='#161b22', fg='#58a6ff', 
                font=('Segoe UI', 14, 'bold')).pack()
        
        # First row - Algorithm and Speed
        row1 = tk.Frame(control_frame, bg='#161b22')
        row1.pack(fill=tk.X, padx=20, pady=5)
        
        tk.Label(row1, text="Algorithm:", bg='#161b22', fg='#f0f6fc', font=('Segoe UI', 11)).pack(side=tk.LEFT)
        self.algorithm_var = tk.StringVar(value="Bubble Sort")
        algorithm_menu = ttk.Combobox(row1, textvariable=self.algorithm_var, 
                                    values=["Linear Sort", "Bubble Sort", "Insertion Sort", "Selection Sort", "Quick Sort", "Merge Sort"],
                                    state="readonly", width=15, font=('Segoe UI', 10))
        algorithm_menu.pack(side=tk.LEFT, padx=10)
        algorithm_menu.bind('<<ComboboxSelected>>', self.on_algorithm_change)
        
        tk.Label(row1, text="Speed:", bg='#161b22', fg='#f0f6fc', font=('Segoe UI', 11)).pack(side=tk.LEFT, padx=(30, 5))
        self.speed_var = tk.IntVar(value=50)
        speed_scale = tk.Scale(row1, from_=1, to=100, orient=tk.HORIZONTAL, 
                              variable=self.speed_var, bg='#161b22', fg='#58a6ff', 
                              highlightbackground='#161b22', length=150, troughcolor='#21262d')
        speed_scale.pack(side=tk.LEFT, padx=5)
        
        # Second row - Array input
        row2 = tk.Frame(control_frame, bg='#161b22')
        row2.pack(fill=tk.X, padx=20, pady=5)
        
        tk.Label(row2, text="Custom Array:", bg='#161b22', fg='#f0f6fc', font=('Segoe UI', 11)).pack(side=tk.LEFT)
        self.array_entry = tk.Entry(row2, width=35, font=('Consolas', 10), bg='#0d1117', fg='#f0f6fc', 
                                   insertbackground='#58a6ff', relief=tk.FLAT, bd=5)
        self.array_entry.pack(side=tk.LEFT, padx=10)
        self.array_entry.insert(0, "30,15,45,25,60,10,35,50,20,40")
        
        # Third row - Buttons
        row3 = tk.Frame(control_frame, bg='#161b22')
        row3.pack(fill=tk.X, padx=20, pady=15)
        
        buttons = [
            ("Set Array", self.set_custom_array, '#238636'),
            ("Random", self.generate_random_array, '#da3633'),
            ("Sort", self.start_sorting, '#1f6feb'),
            ("Reset", self.reset_array, '#8b949e')
        ]
        
        for text, command, color in buttons:
            btn = tk.Button(row3, text=text, command=command, bg=color, fg='white', 
                           font=('Segoe UI', 10, 'bold'), relief=tk.FLAT, padx=15, pady=5,
                           activebackground=color, cursor='hand2')
            btn.pack(side=tk.LEFT, padx=5)
        
        # Canvas for visualization with border
        canvas_frame = tk.Frame(left_panel, bg='#21262d', relief=tk.RAISED, bd=2)
        canvas_frame.pack(fill=tk.BOTH, expand=True)
        
        canvas_title = tk.Label(canvas_frame, text="Visualization", bg='#21262d', fg='#58a6ff', 
                               font=('Segoe UI', 12, 'bold'))
        canvas_title.pack(pady=5)
        
        self.canvas = tk.Canvas(canvas_frame, bg='#0d1117', height=400, highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
        right_panel = tk.Frame(main_frame, bg='#0d1117', width=450)
        right_panel.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        right_panel.pack_propagate(False)
        
        code_container = tk.Frame(right_panel, bg='#161b22', relief=tk.RAISED, bd=3)
        code_container.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        header_frame = tk.Frame(code_container, bg='#21262d', height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="Source Code", bg='#21262d', fg='#58a6ff', 
                              font=('Segoe UI', 14, 'bold'))
        title_label.pack(pady=8)
        
        controls_frame = tk.Frame(code_container, bg='#161b22', height=50)
        controls_frame.pack(fill=tk.X, padx=15, pady=5)
        controls_frame.pack_propagate(False)
        
        lang_label = tk.Label(controls_frame, text="Language:", bg='#161b22', fg='#f0f6fc', 
                             font=('Segoe UI', 11, 'bold'))
        lang_label.pack(side=tk.LEFT, pady=10)
        
        self.language_var = tk.StringVar(value="Python")
        lang_style = ttk.Style()
        lang_style.configure('Code.TCombobox', fieldbackground='#21262d', background='#21262d')
        
        lang_menu = ttk.Combobox(controls_frame, textvariable=self.language_var, 
                                values=["Python", "Java", "C++", "JavaScript"],
                                state="readonly", width=15, font=('Segoe UI', 10, 'bold'),
                                style='Code.TCombobox')
        lang_menu.pack(side=tk.LEFT, padx=15, pady=10)
        lang_menu.bind('<<ComboboxSelected>>', self.update_code_display)
        
        code_frame = tk.Frame(code_container, bg='#0d1117', relief=tk.SUNKEN, bd=2)
        code_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        
        self.code_text = scrolledtext.ScrolledText(code_frame, bg='#0d1117', fg='#e6edf3', 
                                                  font=('JetBrains Mono', 10), wrap=tk.NONE,
                                                  insertbackground='#58a6ff', selectbackground='#264f78',
                                                  relief=tk.FLAT, bd=0, padx=10, pady=10, state='disabled')
        self.code_text.pack(fill=tk.BOTH, expand=True)
        
        complexity_frame = tk.Frame(code_container, bg='#161b22', height=120)
        complexity_frame.pack(fill=tk.X, padx=15, pady=(0, 15))
        complexity_frame.pack_propagate(False)
        
        complexity_title = tk.Label(complexity_frame, text="Time Complexity", bg='#161b22', fg='#58a6ff', 
                                   font=('Segoe UI', 12, 'bold'))
        complexity_title.pack(pady=(10, 5))
        
        complexity_grid = tk.Frame(complexity_frame, bg='#161b22')
        complexity_grid.pack(fill=tk.X, padx=10)
        
        cases = [('Best:', '#4ade80'), ('Average:', '#fbbf24'), ('Worst:', '#f87171')]
        
        for i, (label, color) in enumerate(cases):
            case_frame = tk.Frame(complexity_grid, bg='#161b22')
            case_frame.pack(fill=tk.X, pady=2)
            
            tk.Label(case_frame, text=label, bg='#161b22', fg=color, 
                    font=('Segoe UI', 10, 'bold')).pack(side=tk.LEFT)
            
            if i == 0:
                self.best_label = tk.Label(case_frame, text="O(n²)", bg='#21262d', fg='#e6edf3', 
                                         font=('JetBrains Mono', 10), padx=8, pady=2)
                self.best_label.pack(side=tk.RIGHT)
            elif i == 1:
                self.avg_label = tk.Label(case_frame, text="O(n²)", bg='#21262d', fg='#e6edf3', 
                                        font=('JetBrains Mono', 10), padx=8, pady=2)
                self.avg_label.pack(side=tk.RIGHT)
            else:
                self.worst_label = tk.Label(case_frame, text="O(n²)", bg='#21262d', fg='#e6edf3', 
                                          font=('JetBrains Mono', 10), padx=8, pady=2)
                self.worst_label.pack(side=tk.RIGHT)
        
        self.update_code_display()
        self.update_complexity_display()
    
    def draw_array(self, highlight_indices=None, colors=None):
        self.canvas.delete("all")
        if not self.array:
            return
            
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        if canvas_width <= 1:
            self.root.after(100, self.draw_array)
            return
            
        bar_width = max(20, (canvas_width - 40) // len(self.array))
        max_val = max(self.array) if self.array else 1
        
        for i, val in enumerate(self.array):
            x1 = 20 + i * bar_width
            y1 = canvas_height - 30
            x2 = x1 + bar_width - 3
            y2 = canvas_height - 30 - (val / max_val) * (canvas_height - 80)
            
            if highlight_indices and i in highlight_indices:
                if colors and len(colors) > highlight_indices.index(i):
                    color = colors[highlight_indices.index(i)]
                else:
                    color = '#ffd700'
            else:
                color = self.colors[i % len(self.colors)]
            
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline='#21262d', width=2)
            
            self.canvas.create_rectangle(x1+2, y1+2, x2+2, y2+2, fill='#000000', outline='', stipple='gray25')
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline='#58a6ff', width=1)
            
            text_y = y2 - 15 if y2 > canvas_height - 60 else y2 + 15
            self.canvas.create_text(x1 + bar_width//2, text_y, text=str(val), 
                                  fill='#f0f6fc', font=('Segoe UI', 9, 'bold'))
        
        self.root.update()
    
    def set_custom_array(self):
        try:
            input_text = self.array_entry.get().strip()
            new_array = [int(x.strip()) for x in input_text.split(',') if x.strip()]
            if len(new_array) > 20:
                messagebox.showwarning("Warning", "Array size limited to 20 elements")
                new_array = new_array[:20]
            self.array = new_array
            self.original_array = self.array.copy()
            self.draw_array()
        except ValueError:
            messagebox.showerror("Error", "Please enter valid comma-separated integers")
    
    def generate_random_array(self):
        self.array = [random.randint(5, 100) for _ in range(random.randint(8, 15))]
        self.original_array = self.array.copy()
        self.array_entry.delete(0, tk.END)
        self.array_entry.insert(0, ','.join(map(str, self.array)))
        self.draw_array()
    
    def reset_array(self):
        self.array = self.original_array.copy()
        self.draw_array()
    
    def start_sorting(self):
        if self.sorting:
            return
        
        algorithm = self.algorithm_var.get()
        self.sorting = True
        
        def sort_thread():
            try:
                if algorithm == "Linear Sort":
                    self.linear_sort()
                elif algorithm == "Bubble Sort":
                    self.bubble_sort()
                elif algorithm == "Insertion Sort":
                    self.insertion_sort()
                elif algorithm == "Selection Sort":
                    self.selection_sort()
                elif algorithm == "Quick Sort":
                    self.quick_sort(0, len(self.array) - 1)
                elif algorithm == "Merge Sort":
                    self.merge_sort(0, len(self.array) - 1)
            finally:
                self.sorting = False
                self.draw_array()
        
        threading.Thread(target=sort_thread, daemon=True).start()
    
    def get_delay(self):
        return (101 - self.speed_var.get()) / 1000
    
    def linear_sort(self):
        n = len(self.array)
        for i in range(n):
            min_val = self.array[i]
            min_idx = i
            
            for j in range(i, n):
                self.draw_array(highlight_indices=[j, min_idx], colors=['#ff6b6b', '#feca57'])
                time.sleep(self.get_delay())
                
                if self.array[j] < min_val:
                    min_val = self.array[j]
                    min_idx = j
                    self.draw_array(highlight_indices=[j, min_idx], colors=['#4ecdc4', '#feca57'])
                    time.sleep(self.get_delay())
            
            if min_idx != i:
                self.array[i], self.array[min_idx] = self.array[min_idx], self.array[i]
                self.draw_array(highlight_indices=[i, min_idx], colors=['#96ceb4', '#96ceb4'])
                time.sleep(self.get_delay())
            
            self.draw_array(highlight_indices=list(range(i + 1)), colors=['#96ceb4'] * (i + 1))
            time.sleep(self.get_delay())
    
    def bubble_sort(self):
        n = len(self.array)
        for i in range(n):
            for j in range(0, n - i - 1):
                self.draw_array(highlight_indices=[j, j + 1], colors=['#ff0000', '#00ff00'])
                time.sleep(self.get_delay())
                
                if self.array[j] > self.array[j + 1]:
                    self.array[j], self.array[j + 1] = self.array[j + 1], self.array[j]
                    self.draw_array(highlight_indices=[j, j + 1], colors=['#ffff00', '#ffff00'])
                    time.sleep(self.get_delay())
    
    def insertion_sort(self):
        for i in range(1, len(self.array)):
            key = self.array[i]
            j = i - 1
            
            self.draw_array(highlight_indices=[i], colors=['#ff0000'])
            time.sleep(self.get_delay())
            
            while j >= 0 and self.array[j] > key:
                self.array[j + 1] = self.array[j]
                self.draw_array(highlight_indices=[j, j + 1], colors=['#ffff00', '#00ff00'])
                time.sleep(self.get_delay())
                j -= 1
            
            self.array[j + 1] = key
            self.draw_array(highlight_indices=[j + 1], colors=['#00ff00'])
            time.sleep(self.get_delay())
    
    def selection_sort(self):
        n = len(self.array)
        for i in range(n):
            min_idx = i
            self.draw_array(highlight_indices=[i], colors=['#ff0000'])
            time.sleep(self.get_delay())
            
            for j in range(i + 1, n):
                self.draw_array(highlight_indices=[i, j, min_idx], colors=['#ff0000', '#00ff00', '#ffff00'])
                time.sleep(self.get_delay())
                
                if self.array[j] < self.array[min_idx]:
                    min_idx = j
            
            self.array[i], self.array[min_idx] = self.array[min_idx], self.array[i]
            self.draw_array(highlight_indices=[i, min_idx], colors=['#00ff00', '#00ff00'])
            time.sleep(self.get_delay())
    
    def quick_sort(self, low, high):
        if low < high:
            pi = self.partition(low, high)
            self.quick_sort(low, pi - 1)
            self.quick_sort(pi + 1, high)
    
    def partition(self, low, high):
        pivot = self.array[high]
        i = low - 1
        
        for j in range(low, high):
            self.draw_array(highlight_indices=[j, high, i + 1], colors=['#00ff00', '#ff0000', '#ffff00'])
            time.sleep(self.get_delay())
            
            if self.array[j] <= pivot:
                i += 1
                self.array[i], self.array[j] = self.array[j], self.array[i]
                self.draw_array(highlight_indices=[i, j], colors=['#ffff00', '#ffff00'])
                time.sleep(self.get_delay())
        
        self.array[i + 1], self.array[high] = self.array[high], self.array[i + 1]
        self.draw_array(highlight_indices=[i + 1, high], colors=['#00ff00', '#00ff00'])
        time.sleep(self.get_delay())
        return i + 1
    
    def merge_sort(self, left, right):
        if left < right:
            mid = (left + right) // 2
            self.merge_sort(left, mid)
            self.merge_sort(mid + 1, right)
            self.merge(left, mid, right)
    
    def merge(self, left, mid, right):
        left_arr = self.array[left:mid + 1]
        right_arr = self.array[mid + 1:right + 1]
        
        i = j = 0
        k = left
        
        while i < len(left_arr) and j < len(right_arr):
            self.draw_array(highlight_indices=[k], colors=['#ffff00'])
            time.sleep(self.get_delay())
            
            if left_arr[i] <= right_arr[j]:
                self.array[k] = left_arr[i]
                i += 1
            else:
                self.array[k] = right_arr[j]
                j += 1
            k += 1
            
            self.draw_array(highlight_indices=[k - 1], colors=['#00ff00'])
            time.sleep(self.get_delay())
        
        while i < len(left_arr):
            self.array[k] = left_arr[i]
            self.draw_array(highlight_indices=[k], colors=['#00ff00'])
            time.sleep(self.get_delay())
            i += 1
            k += 1
        
        while j < len(right_arr):
            self.array[k] = right_arr[j]
            self.draw_array(highlight_indices=[k], colors=['#00ff00'])
            time.sleep(self.get_delay())
            j += 1
            k += 1
    
    def load_code_snippets(self):
        return {
            "Linear Sort": {
                "Python": '''def linear_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr''',
                "Java": '''public static void linearSort(int[] arr) {
    int n = arr.length;
    for (int i = 0; i < n; i++) {
        int minIdx = i;
        for (int j = i; j < n; j++) {
            if (arr[j] < arr[minIdx]) {
                minIdx = j;
            }
        }
        int temp = arr[i];
        arr[i] = arr[minIdx];
        arr[minIdx] = temp;
    }
}''',
                "C++": '''void linearSort(vector<int>& arr) {
    int n = arr.size();
    for (int i = 0; i < n; i++) {
        int minIdx = i;
        for (int j = i; j < n; j++) {
            if (arr[j] < arr[minIdx]) {
                minIdx = j;
            }
        }
        swap(arr[i], arr[minIdx]);
    }
}''',
                "JavaScript": '''function linearSort(arr) {
    const n = arr.length;
    for (let i = 0; i < n; i++) {
        let minIdx = i;
        for (let j = i; j < n; j++) {
            if (arr[j] < arr[minIdx]) {
                minIdx = j;
            }
        }
        [arr[i], arr[minIdx]] = [arr[minIdx], arr[i]];
    }
    return arr;
}'''
            },
            "Bubble Sort": {
                "Python": '''def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr''',
                "Java": '''public static void bubbleSort(int[] arr) {
    int n = arr.length;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (arr[j] > arr[j + 1]) {
                int temp = arr[j];
                arr[j] = arr[j + 1];
                arr[j + 1] = temp;
            }
        }
    }
}''',
                "C++": '''void bubbleSort(vector<int>& arr) {
    int n = arr.size();
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (arr[j] > arr[j + 1]) {
                swap(arr[j], arr[j + 1]);
            }
        }
    }
}''',
                "JavaScript": '''function bubbleSort(arr) {
    const n = arr.length;
    for (let i = 0; i < n; i++) {
        for (let j = 0; j < n - i - 1; j++) {
            if (arr[j] > arr[j + 1]) {
                [arr[j], arr[j + 1]] = [arr[j + 1], arr[j]];
            }
        }
    }
    return arr;
}'''
            },
            "Insertion Sort": {
                "Python": '''def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr''',
                "Java": '''public static void insertionSort(int[] arr) {
    for (int i = 1; i < arr.length; i++) {
        int key = arr[i];
        int j = i - 1;
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j--;
        }
        arr[j + 1] = key;
    }
}''',
                "C++": '''void insertionSort(vector<int>& arr) {
    for (int i = 1; i < arr.size(); i++) {
        int key = arr[i];
        int j = i - 1;
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j--;
        }
        arr[j + 1] = key;
    }
}''',
                "JavaScript": '''function insertionSort(arr) {
    for (let i = 1; i < arr.length; i++) {
        let key = arr[i];
        let j = i - 1;
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j--;
        }
        arr[j + 1] = key;
    }
    return arr;
}'''
            },
            "Selection Sort": {
                "Python": '''def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr''',
                "Java": '''public static void selectionSort(int[] arr) {
    int n = arr.length;
    for (int i = 0; i < n; i++) {
        int minIdx = i;
        for (int j = i + 1; j < n; j++) {
            if (arr[j] < arr[minIdx]) {
                minIdx = j;
            }
        }
        int temp = arr[i];
        arr[i] = arr[minIdx];
        arr[minIdx] = temp;
    }
}''',
                "C++": '''void selectionSort(vector<int>& arr) {
    int n = arr.size();
    for (int i = 0; i < n; i++) {
        int minIdx = i;
        for (int j = i + 1; j < n; j++) {
            if (arr[j] < arr[minIdx]) {
                minIdx = j;
            }
        }
        swap(arr[i], arr[minIdx]);
    }
}''',
                "JavaScript": '''function selectionSort(arr) {
    const n = arr.length;
    for (let i = 0; i < n; i++) {
        let minIdx = i;
        for (let j = i + 1; j < n; j++) {
            if (arr[j] < arr[minIdx]) {
                minIdx = j;
            }
        }
        [arr[i], arr[minIdx]] = [arr[minIdx], arr[i]];
    }
    return arr;
}'''
            },
            "Quick Sort": {
                "Python": '''def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1''',
                "Java": '''public static void quickSort(int[] arr, int low, int high) {
    if (low < high) {
        int pi = partition(arr, low, high);
        quickSort(arr, low, pi - 1);
        quickSort(arr, pi + 1, high);
    }
}

static int partition(int[] arr, int low, int high) {
    int pivot = arr[high];
    int i = low - 1;
    for (int j = low; j < high; j++) {
        if (arr[j] <= pivot) {
            i++;
            int temp = arr[i];
            arr[i] = arr[j];
            arr[j] = temp;
        }
    }
    int temp = arr[i + 1];
    arr[i + 1] = arr[high];
    arr[high] = temp;
    return i + 1;
}''',
                "C++": '''void quickSort(vector<int>& arr, int low, int high) {
    if (low < high) {
        int pi = partition(arr, low, high);
        quickSort(arr, low, pi - 1);
        quickSort(arr, pi + 1, high);
    }
}

int partition(vector<int>& arr, int low, int high) {
    int pivot = arr[high];
    int i = low - 1;
    for (int j = low; j < high; j++) {
        if (arr[j] <= pivot) {
            i++;
            swap(arr[i], arr[j]);
        }
    }
    swap(arr[i + 1], arr[high]);
    return i + 1;
}''',
                "JavaScript": '''function quickSort(arr, low = 0, high = arr.length - 1) {
    if (low < high) {
        const pi = partition(arr, low, high);
        quickSort(arr, low, pi - 1);
        quickSort(arr, pi + 1, high);
    }
    return arr;
}

function partition(arr, low, high) {
    const pivot = arr[high];
    let i = low - 1;
    for (let j = low; j < high; j++) {
        if (arr[j] <= pivot) {
            i++;
            [arr[i], arr[j]] = [arr[j], arr[i]];
        }
    }
    [arr[i + 1], arr[high]] = [arr[high], arr[i + 1]];
    return i + 1;
}'''
            },
            "Merge Sort": {
                "Python": '''def merge_sort(arr, left, right):
    if left < right:
        mid = (left + right) // 2
        merge_sort(arr, left, mid)
        merge_sort(arr, mid + 1, right)
        merge(arr, left, mid, right)

def merge(arr, left, mid, right):
    left_arr = arr[left:mid + 1]
    right_arr = arr[mid + 1:right + 1]
    i = j = 0
    k = left
    while i < len(left_arr) and j < len(right_arr):
        if left_arr[i] <= right_arr[j]:
            arr[k] = left_arr[i]
            i += 1
        else:
            arr[k] = right_arr[j]
            j += 1
        k += 1
    while i < len(left_arr):
        arr[k] = left_arr[i]
        i += 1
        k += 1
    while j < len(right_arr):
        arr[k] = right_arr[j]
        j += 1
        k += 1''',
                "Java": '''public static void mergeSort(int[] arr, int left, int right) {
    if (left < right) {
        int mid = (left + right) / 2;
        mergeSort(arr, left, mid);
        mergeSort(arr, mid + 1, right);
        merge(arr, left, mid, right);
    }
}

static void merge(int[] arr, int left, int mid, int right) {
    int[] leftArr = Arrays.copyOfRange(arr, left, mid + 1);
    int[] rightArr = Arrays.copyOfRange(arr, mid + 1, right + 1);
    int i = 0, j = 0, k = left;
    while (i < leftArr.length && j < rightArr.length) {
        if (leftArr[i] <= rightArr[j]) {
            arr[k++] = leftArr[i++];
        } else {
            arr[k++] = rightArr[j++];
        }
    }
    while (i < leftArr.length) arr[k++] = leftArr[i++];
    while (j < rightArr.length) arr[k++] = rightArr[j++];
}''',
                "C++": '''void mergeSort(vector<int>& arr, int left, int right) {
    if (left < right) {
        int mid = (left + right) / 2;
        mergeSort(arr, left, mid);
        mergeSort(arr, mid + 1, right);
        merge(arr, left, mid, right);
    }
}

void merge(vector<int>& arr, int left, int mid, int right) {
    vector<int> leftArr(arr.begin() + left, arr.begin() + mid + 1);
    vector<int> rightArr(arr.begin() + mid + 1, arr.begin() + right + 1);
    int i = 0, j = 0, k = left;
    while (i < leftArr.size() && j < rightArr.size()) {
        if (leftArr[i] <= rightArr[j]) {
            arr[k++] = leftArr[i++];
        } else {
            arr[k++] = rightArr[j++];
        }
    }
    while (i < leftArr.size()) arr[k++] = leftArr[i++];
    while (j < rightArr.size()) arr[k++] = rightArr[j++];
}''',
                "JavaScript": '''function mergeSort(arr, left = 0, right = arr.length - 1) {
    if (left < right) {
        const mid = Math.floor((left + right) / 2);
        mergeSort(arr, left, mid);
        mergeSort(arr, mid + 1, right);
        merge(arr, left, mid, right);
    }
    return arr;
}

function merge(arr, left, mid, right) {
    const leftArr = arr.slice(left, mid + 1);
    const rightArr = arr.slice(mid + 1, right + 1);
    let i = 0, j = 0, k = left;
    while (i < leftArr.length && j < rightArr.length) {
        if (leftArr[i] <= rightArr[j]) {
            arr[k++] = leftArr[i++];
        } else {
            arr[k++] = rightArr[j++];
        }
    }
    while (i < leftArr.length) arr[k++] = leftArr[i++];
    while (j < rightArr.length) arr[k++] = rightArr[j++];
}'''
            }
        }
    
    def load_complexity_data(self):
        return {
            "Linear Sort": {"best": "O(n²)", "average": "O(n²)", "worst": "O(n²)"},
            "Bubble Sort": {"best": "O(n)", "average": "O(n²)", "worst": "O(n²)"},
            "Insertion Sort": {"best": "O(n)", "average": "O(n²)", "worst": "O(n²)"},
            "Selection Sort": {"best": "O(n²)", "average": "O(n²)", "worst": "O(n²)"},
            "Quick Sort": {"best": "O(n log n)", "average": "O(n log n)", "worst": "O(n²)"},
            "Merge Sort": {"best": "O(n log n)", "average": "O(n log n)", "worst": "O(n log n)"}
        }
    
    def on_algorithm_change(self, event=None):
        self.update_code_display()
        self.update_complexity_display()
    
    def update_code_display(self, event=None):
        algorithm = self.algorithm_var.get()
        language = self.language_var.get()
        
        if algorithm in self.code_snippets and language in self.code_snippets[algorithm]:
            code = self.code_snippets[algorithm][language]
            self.code_text.config(state='normal')  # Enable editing temporarily
            self.code_text.delete(1.0, tk.END)
            self.code_text.insert(1.0, code)
            
            self.code_text.tag_configure("keyword", foreground="#ff7b72")
            self.code_text.tag_configure("string", foreground="#a5d6ff")
            self.code_text.tag_configure("function", foreground="#d2a8ff")
            self.code_text.tag_configure("number", foreground="#79c0ff")
            
            keywords = ['def', 'for', 'while', 'if', 'else', 'return', 'int', 'void', 'public', 'static', 
                       'function', 'let', 'const', 'vector', 'Arrays']
            
            content = self.code_text.get(1.0, tk.END)
            for keyword in keywords:
                start = 1.0
                while True:
                    pos = self.code_text.search(keyword, start, tk.END)
                    if not pos:
                        break
                    end = f"{pos}+{len(keyword)}c"
                    self.code_text.tag_add("keyword", pos, end)
                    start = end
            
            self.code_text.config(state='disabled')  # Disable editing again
    
    def update_complexity_display(self):
        algorithm = self.algorithm_var.get()
        if algorithm in self.complexity_data:
            data = self.complexity_data[algorithm]
            self.best_label.config(text=data["best"])
            self.avg_label.config(text=data["average"])
            self.worst_label.config(text=data["worst"])

if __name__ == "__main__":
    root = tk.Tk()
    app = SortingVisualizer(root)
    root.mainloop()