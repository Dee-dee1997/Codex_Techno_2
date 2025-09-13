import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

class BMICalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced BMI Calculator")
        self.root.geometry("850x850")
        self.root.configure(bg='#f0f0f0')
        
        # Data storage
        self.data_file = "bmi_data.json"
        self.users_data = self.load_data()
        
        # Current user
        self.current_user = tk.StringVar()
        
        # BMI categories
        self.bmi_categories = {
            "Underweight": (0, 18.5, "#3498db"),
            "Normal weight": (18.5, 25, "#27ae60"),
            "Overweight": (25, 30, "#f39c12"),
            "Obese": (30, float('inf'), "#e74c3c")
        }
        
        self.setup_ui()
        self.update_user_list()
    
    def load_data(self):
        """Load user data from JSON file"""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            messagebox.showerror("Error", f"Error loading data: {str(e)}")
        return {}
    
    def save_data(self):
        """Save user data to JSON file"""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(self.users_data, f, indent=2)
        except Exception as e:
            messagebox.showerror("Error", f"Error saving data: {str(e)}")
    
    def setup_ui(self):
        """Create the user interface"""
        # Main title
        title_label = tk.Label(self.root, text="Advanced BMI Calculator", 
                              font=("Arial", 20, "bold"), bg='#f0f0f0', fg='#2c3e50')
        title_label.pack(pady=10)
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Calculator tab
        self.calc_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.calc_frame, text="BMI Calculator")
        self.setup_calculator_tab()
        
        # History tab
        self.history_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.history_frame, text="History & Analytics")
        self.setup_history_tab()
    
    def setup_calculator_tab(self):
        """Setup the BMI calculator interface"""
        # User selection frame
        user_frame = tk.Frame(self.calc_frame, bg='white', relief='raised', bd=1)
        user_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(user_frame, text="Select User:", font=("Arial", 12, "bold"), 
                bg='white').pack(side='left', padx=10, pady=10)
        
        self.user_combo = ttk.Combobox(user_frame, textvariable=self.current_user, 
                                       width=20, font=("Arial", 10))
        self.user_combo.pack(side='left', padx=5, pady=10)
        
        tk.Button(user_frame, text="New User", command=self.add_new_user,
                 bg='#3498db', fg='white', font=("Arial", 10)).pack(side='left', padx=5, pady=10)
        
        # Input frame
        input_frame = tk.Frame(self.calc_frame, bg='white', relief='raised', bd=1)
        input_frame.pack(fill='x', padx=20, pady=10)
        
        # Weight input
        weight_frame = tk.Frame(input_frame, bg='white')
        weight_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(weight_frame, text="Weight:", font=("Arial", 12, "bold"), 
                bg='white').pack(side='left')
        
        self.weight_var = tk.StringVar()
        weight_entry = tk.Entry(weight_frame, textvariable=self.weight_var, 
                               font=("Arial", 12), width=10)
        weight_entry.pack(side='left', padx=10)
        
        self.weight_unit = tk.StringVar(value="kg")
        ttk.Radiobutton(weight_frame, text="kg", variable=self.weight_unit, 
                       value="kg").pack(side='left', padx=5)
        ttk.Radiobutton(weight_frame, text="lbs", variable=self.weight_unit, 
                       value="lbs").pack(side='left')
        
        # Height input
        height_frame = tk.Frame(input_frame, bg='white')
        height_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(height_frame, text="Height:", font=("Arial", 12, "bold"), 
                bg='white').pack(side='left')
        
        self.height_var = tk.StringVar()
        height_entry = tk.Entry(height_frame, textvariable=self.height_var, 
                               font=("Arial", 12), width=10)
        height_entry.pack(side='left', padx=10)
        
        self.height_unit = tk.StringVar(value="cm")
        ttk.Radiobutton(height_frame, text="cm", variable=self.height_unit, 
                       value="cm").pack(side='left', padx=5)
        ttk.Radiobutton(height_frame, text="ft/in", variable=self.height_unit, 
                       value="ft").pack(side='left')
        
        # Calculate button
        calc_button = tk.Button(input_frame, text="Calculate BMI", 
                               command=self.calculate_bmi,
                               bg='#27ae60', fg='white', font=("Arial", 14, "bold"),
                               pady=10)
        calc_button.pack(pady=20)
        
        # Result frame
        self.result_frame = tk.Frame(self.calc_frame, bg='white', relief='raised', bd=1)
        self.result_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.result_label = tk.Label(self.result_frame, text="Enter your measurements and click Calculate BMI",
                                    font=("Arial", 14), bg='white', fg='#7f8c8d')
        self.result_label.pack(expand=True)
    
    def setup_history_tab(self):
        """Setup the history and analytics interface"""
        # Control frame
        control_frame = tk.Frame(self.history_frame)
        control_frame.pack(fill='x', padx=10, pady=5)
        
        tk.Label(control_frame, text="User:", font=("Arial", 10, "bold")).pack(side='left')
        
        self.history_user = tk.StringVar()
        history_combo = ttk.Combobox(control_frame, textvariable=self.history_user, 
                                    width=15, font=("Arial", 9))
        history_combo.pack(side='left', padx=5)
        
        tk.Button(control_frame, text="Show History", command=self.show_user_history,
                 bg='#3498db', fg='white').pack(side='left', padx=5)
        
        tk.Button(control_frame, text="Export Data", command=self.export_data,
                 bg='#9b59b6', fg='white').pack(side='left', padx=5)
        
        # History display frame
        self.history_display = tk.Frame(self.history_frame)
        self.history_display.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Initially show instructions
        instructions = tk.Label(self.history_display, 
                               text="Select a user and click 'Show History' to view BMI trends and statistics",
                               font=("Arial", 12), fg='#7f8c8d')
        instructions.pack(expand=True)
    
    def validate_input(self, weight_str, height_str):
        """Validate user input"""
        try:
            weight = float(weight_str)
            height = float(height_str)
            
            # Convert units if necessary
            if self.weight_unit.get() == "lbs":
                weight = weight * 0.453592  # Convert lbs to kg
            
            if self.height_unit.get() == "ft":
                # Assume format like "5.8" for 5 feet 8 inches
                feet = int(height)
                inches = (height - feet) * 10
                height = (feet * 12 + inches) * 2.54  # Convert to cm
            
            # Reasonable ranges
            if not (30 <= weight <= 300):  # kg
                raise ValueError("Weight must be between 30-300 kg")
            
            if not (100 <= height <= 250):  # cm
                raise ValueError("Height must be between 100-250 cm")
            
            return weight, height / 100  # Return weight in kg, height in meters
            
        except ValueError as e:
            if "could not convert" in str(e):
                raise ValueError("Please enter valid numbers")
            raise e
    
    def calculate_bmi(self):
        """Calculate BMI and display result"""
        try:
            if not self.current_user.get():
                messagebox.showerror("Error", "Please select or create a user first")
                return
            
            weight, height = self.validate_input(self.weight_var.get(), self.height_var.get())
            
            # Calculate BMI
            bmi = weight / (height ** 2)
            
            # Determine category
            category = self.get_bmi_category(bmi)
            
            # Store the result
            self.store_bmi_result(bmi, weight, height * 100, category)
            
            # Display result
            self.display_result(bmi, category)
            
        except ValueError as e:
            messagebox.showerror("Input Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {str(e)}")
    
    def get_bmi_category(self, bmi):
        """Determine BMI category"""
        for category, (min_val, max_val, color) in self.bmi_categories.items():
            if min_val <= bmi < max_val:
                return category
        return "Obese"  # fallback
    
    def store_bmi_result(self, bmi, weight, height, category):
        """Store BMI result in user data"""
        user = self.current_user.get()
        if user not in self.users_data:
            self.users_data[user] = []
        
        result = {
            "date": datetime.now().isoformat(),
            "bmi": round(bmi, 2),
            "weight": round(weight, 2),
            "height": round(height, 2),
            "category": category
        }
        
        self.users_data[user].append(result)
        self.save_data()
    
    def display_result(self, bmi, category):
        """Display BMI result"""
        # Clear previous result
        for widget in self.result_frame.winfo_children():
            widget.destroy()
        
        # BMI value
        bmi_label = tk.Label(self.result_frame, text=f"Your BMI: {bmi:.2f}",
                            font=("Arial", 24, "bold"), bg='white')
        bmi_label.pack(pady=20)
        
        # Category
        color = self.bmi_categories[category][2]
        category_label = tk.Label(self.result_frame, text=f"Category: {category}",
                                 font=("Arial", 18), bg='white', fg=color)
        category_label.pack(pady=10)
        
        # BMI scale visualization
        self.create_bmi_scale(bmi)
        
        # Health information
        health_info = self.get_health_info(category)
        info_label = tk.Label(self.result_frame, text=health_info,
                             font=("Arial", 12), bg='white', fg='#34495e',
                             wraplength=600, justify='center')
        info_label.pack(pady=20)
    
    def create_bmi_scale(self, current_bmi):
        """Create a visual BMI scale"""
        import matplotlib.pyplot as plt
        from matplotlib.patches import Rectangle
        
        fig, ax = plt.subplots(figsize=(8, 2))
        fig.patch.set_facecolor('white')
        
        # BMI ranges
        ranges = [
            (0, 18.5, '#3498db', 'Underweight'),
            (18.5, 25, '#27ae60', 'Normal'),
            (25, 30, '#f39c12', 'Overweight'),
            (30, 40, '#e74c3c', 'Obese')
        ]
        
        for i, (start, end, color, label) in enumerate(ranges):
            rect = Rectangle((start, 0), end-start, 1, facecolor=color, alpha=0.7)
            ax.add_patch(rect)
            ax.text(start + (end-start)/2, 0.5, label, ha='center', va='center', 
                   fontweight='bold', fontsize=10)
        
        # Current BMI indicator
        ax.plot([current_bmi, current_bmi], [0, 1], 'k-', linewidth=3)
        ax.plot(current_bmi, 0.5, 'ko', markersize=10)
        ax.text(current_bmi, 1.2, f'Your BMI\n{current_bmi:.1f}', 
               ha='center', va='bottom', fontweight='bold', fontsize=12)
        
        ax.set_xlim(15, 35)
        ax.set_ylim(0, 1.5)
        ax.set_xlabel('BMI Value', fontsize=12)
        ax.set_title('BMI Scale', fontsize=14, fontweight='bold', pad=20)
        ax.set_yticks([])
        
        # Embed in tkinter
        canvas = FigureCanvasTkAgg(fig, self.result_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=10)
    
    def get_health_info(self, category):
        """Get health information based on BMI category"""
        info = {
            "Underweight": "You may need to gain weight. Consider consulting a healthcare provider for personalized advice.",
            "Normal weight": "Congratulations! You have a healthy weight. Maintain your current lifestyle.",
            "Overweight": "Consider adopting a healthier lifestyle with regular exercise and balanced nutrition.",
            "Obese": "It's recommended to consult with a healthcare provider about weight management strategies."
        }
        return info.get(category, "Consult with a healthcare provider for personalized advice.")
    
    def add_new_user(self):
        """Add a new user"""
        dialog = tk.Toplevel(self.root)
        dialog.title("New User")
        dialog.geometry("350x150")
        dialog.configure(bg='white')
        
        tk.Label(dialog, text="Enter user name:", font=("Arial", 12), 
                bg='white').pack(pady=10)
        
        name_var = tk.StringVar()
        entry = tk.Entry(dialog, textvariable=name_var, font=("Arial", 12))
        entry.pack(pady=5)
        entry.focus()
        
        def add_user():
            name = name_var.get().strip()
            if name:
                if name not in self.users_data:
                    self.users_data[name] = []
                    self.current_user.set(name)
                    self.update_user_list()
                    self.save_data()
                    dialog.destroy()
                else:
                    messagebox.showerror("Error", "User already exists")
            else:
                messagebox.showerror("Error", "Please enter a valid name")
        
        tk.Button(dialog, text="Add", command=add_user, 
                 bg='#27ae60', fg='white').pack(pady=10)
    
    def update_user_list(self):
        """Update user selection combo boxes"""
        users = list(self.users_data.keys())
        
        # Update calculator tab combo
        self.user_combo['values'] = users
        
        # Update history tab combo
        if hasattr(self, 'history_user'):
            history_combo = None
            for child in self.history_frame.winfo_children():
                if isinstance(child, tk.Frame):
                    for subchild in child.winfo_children():
                        if isinstance(subchild, ttk.Combobox):
                            subchild['values'] = users
                            break
    
    def show_user_history(self):
        """Display user's BMI history and analytics"""
        user = self.history_user.get()
        if not user or user not in self.users_data:
            messagebox.showerror("Error", "Please select a valid user")
            return
        
        user_data = self.users_data[user]
        if not user_data:
            messagebox.showinfo("Info", "No BMI data found for this user")
            return
        
        # Clear previous display
        for widget in self.history_display.winfo_children():
            widget.destroy()
        
        # Create analytics
        self.create_analytics(user_data)
    
    def create_analytics(self, user_data):
        """Create analytics charts and statistics"""
        # Statistics frame
        stats_frame = tk.Frame(self.history_display, bg='white', relief='raised', bd=1)
        stats_frame.pack(fill='x', padx=5, pady=5)
        
        # Calculate statistics
        bmis = [record['bmi'] for record in user_data]
        latest_bmi = bmis[-1]
        avg_bmi = sum(bmis) / len(bmis)
        min_bmi = min(bmis)
        max_bmi = max(bmis)
        
        # Display statistics
        tk.Label(stats_frame, text="BMI Statistics", font=("Arial", 14, "bold"), 
                bg='white').pack(pady=5)
        
        stats_text = f"Latest BMI: {latest_bmi:.2f} | Average: {avg_bmi:.2f} | Min: {min_bmi:.2f} | Max: {max_bmi:.2f} | Records: {len(user_data)}"
        tk.Label(stats_frame, text=stats_text, font=("Arial", 10), 
                bg='white').pack(pady=5)
        
        # BMI trend chart
        if len(user_data) > 1:
            fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
            fig.patch.set_facecolor('white')
            
            # BMI over time
            dates = [datetime.fromisoformat(record['date']) for record in user_data]
            
            ax1.plot(dates, bmis, 'b-o', linewidth=2, markersize=6)
            ax1.set_title('BMI Trend Over Time', fontsize=14, fontweight='bold')
            ax1.set_ylabel('BMI', fontsize=12)
            ax1.grid(True, alpha=0.3)
            
            # Add BMI category color bands
            ax1.axhspan(0, 18.5, alpha=0.1, color='#3498db', label='Underweight')
            ax1.axhspan(18.5, 25, alpha=0.1, color='#27ae60', label='Normal')
            ax1.axhspan(25, 30, alpha=0.1, color='#f39c12', label='Overweight')
            ax1.axhspan(30, 50, alpha=0.1, color='#e74c3c', label='Obese')
            
            # Category distribution
            categories = [record['category'] for record in user_data]
            category_counts = {}
            for cat in categories:
                category_counts[cat] = category_counts.get(cat, 0) + 1
            
            colors = [self.bmi_categories[cat][2] for cat in category_counts.keys()]
            ax2.pie(category_counts.values(), labels=category_counts.keys(), 
                   autopct='%1.1f%%', colors=colors)
            ax2.set_title('BMI Category Distribution', fontsize=14, fontweight='bold')
            
            plt.tight_layout()
            
            # Embed chart
            canvas = FigureCanvasTkAgg(fig, self.history_display)
            canvas.draw()
            canvas.get_tk_widget().pack(fill='both', expand=True, padx=5, pady=5)
        else:
            tk.Label(self.history_display, text="Need at least 2 records to show trends", 
                    font=("Arial", 12), fg='#7f8c8d').pack(expand=True)
    
    def export_data(self):
        """Export user data to CSV"""
        if not self.users_data:
            messagebox.showinfo("Info", "No data to export")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                import csv
                with open(filename, 'w', newline='') as csvfile:
                    writer = csv.writer(csvfile)
                    writer.writerow(['User', 'Date', 'BMI', 'Weight (kg)', 'Height (cm)', 'Category'])
                    
                    for user, records in self.users_data.items():
                        for record in records:
                            writer.writerow([
                                user,
                                record['date'],
                                record['bmi'],
                                record['weight'],
                                record['height'],
                                record['category']
                            ])
                
                messagebox.showinfo("Success", f"Data exported to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export data: {str(e)}")

def main():
    root = tk.Tk()
    app = BMICalculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()