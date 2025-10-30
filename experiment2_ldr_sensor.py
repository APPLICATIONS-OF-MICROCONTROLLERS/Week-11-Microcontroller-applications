# การทดลองที่ 2: การอ่านค่าเซนเซอร์แสง LDR ด้วย ESP32 ADC
# LDR Light Sensor ADC Reading Simulation

import numpy as np
import matplotlib.pyplot as plt
import time
import random
from datetime import datetime

class LDR_Simulator:
    """จำลองการทำงานของเซนเซอร์แสง LDR"""
    
    def __init__(self):
        self.adc_max = 4095  # 12-bit ADC
        self.vref = 3.3  # Reference voltage
        
        # กำหนดช่วงค่า ADC สำหรับแต่ละระดับแสง
        self.light_ranges = {
            'มืด': (100, 600),
            'แสงน้อย': (800, 1500), 
            'แสงปานกลาง': (2000, 3000),
            'แสงจ้า': (3200, 4000)
        }
        
    def simulate_light_reading(self, light_condition=None):
        """
        จำลองการอ่านค่า LDR ตามสภาวะแสง
        
        Args:
            light_condition (str): สภาวะแสง ('มืด', 'แสงน้อย', 'แสงปานกลาง', 'แสงจ้า')
                                 หากไม่ระบุ จะสุ่มเลือก
            
        Returns:
            tuple: (adc_value, voltage, light_percentage, status)
        """
        
        if light_condition and light_condition in self.light_ranges:
            min_val, max_val = self.light_ranges[light_condition]
            adc_value = random.randint(min_val, max_val)
        else:
            # สุ่มสภาวะแสง
            condition = random.choice(list(self.light_ranges.keys()))
            min_val, max_val = self.light_ranges[condition]
            adc_value = random.randint(min_val, max_val)
            
        # เพิ่ม noise เล็กน้อย
        noise = np.random.randint(-20, 21)
        adc_value = max(0, min(self.adc_max, adc_value + noise))
        
        # แปลงเป็นแรงดันและเปอร์เซ็นต์
        voltage = (adc_value / self.adc_max) * self.vref
        light_percentage = (adc_value / self.adc_max) * 100.0
        
        # กำหนดสถานะแสงจากค่าที่อ่านได้
        status = self.determine_light_status(light_percentage)
            
        return adc_value, voltage, light_percentage, status
    
    def determine_light_status(self, light_percentage):
        """กำหนดสถานะแสงจากเปอร์เซ็นต์"""
        if light_percentage < 20:
            return "มืด"
        elif light_percentage < 50:
            return "แสงน้อย"
        elif light_percentage < 80:
            return "แสงปานกลาง"
        else:
            return "แสงจ้า"

def run_ldr_experiment():
    """รันการทดลอง LDR Light Sensor"""
    
    ldr_sim = LDR_Simulator()
    
    print("=" * 50)
    print("การทดลองที่ 2: เซนเซอร์แสง LDR")
    print("=" * 50)
    print("ทดสอบเซนเซอร์แสง LDR ของ ESP32")
    print("Pin: GPIO35 (ADC1_CH7)")
    print("ช่วง: 0-3.3V")
    print("ความละเอียด: 12-bit (0-4095)")
    print("Attenuation: 11dB")
    print("-" * 50)
    
    # จำลองสภาวะแสงต่างๆ ตามลำดับ
    light_conditions = ['มืด', 'แสงน้อย', 'แสงปานกลาง', 'แสงจ้า', 
                       'แสงปานกลาง', 'แสงน้อย', 'มืด']
    
    # เก็บข้อมูลสำหรับการพล็อต
    timestamps = []
    adc_values = []
    voltages = []
    light_percentages = []
    statuses = []
    
    for i, condition in enumerate(light_conditions):
        adc_value, voltage, light_level, status = ldr_sim.simulate_light_reading(condition)
        
        # เก็บข้อมูล
        timestamps.append(i)
        adc_values.append(adc_value)
        voltages.append(voltage)
        light_percentages.append(light_level)
        statuses.append(status)
        
        print(f"[{datetime.now().strftime('%H:%M:%S')}] ADC_LDR: ADC: {adc_value:4d} | แรงดัน: {voltage:.2f}V | ระดับแสง: {light_level:5.1f}% | สถานะ: {status}")
        
        if i < len(light_conditions) - 1:
            time.sleep(1)  # จำลองการหน่วงเวลา
    
    # สร้างกราฟแสดงผล
    create_ldr_plot(timestamps, adc_values, voltages, light_percentages, statuses)
    
    return adc_values, voltages, light_percentages, statuses

def create_ldr_plot(timestamps, adc_values, voltages, light_percentages, statuses):
    """สร้างกราฟแสดงผลการทดลอง LDR"""
    
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(12, 10))
    
    # กราฟ ADC Value vs Time
    ax1.plot(timestamps, adc_values, 'go-', linewidth=2, markersize=8, label='ADC Reading')
    ax1.set_ylabel('ค่า ADC')
    ax1.set_title('การเปลี่ยนแปลงค่า ADC ตามเวลา')
    ax1.grid(True, alpha=0.3)
    ax1.legend()
    ax1.set_ylim(0, 4200)
    
    # กราฟ Voltage vs Time
    ax2.plot(timestamps, voltages, 'bo-', linewidth=2, markersize=8, label='Voltage Reading')
    ax2.set_ylabel('แรงดัน (V)')
    ax2.set_title('การเปลี่ยนแปลงแรงดันตามเวลา')
    ax2.grid(True, alpha=0.3)
    ax2.legend()
    ax2.set_ylim(0, 3.5)
    
    # กราฟ Light Percentage vs Time
    colors = ['red', 'orange', 'yellow', 'green']
    color_map = {'มืด': 'red', 'แสงน้อย': 'orange', 'แสงปานกลาง': 'yellow', 'แสงจ้า': 'green'}
    colors_list = [color_map[status] for status in statuses]
    
    bars = ax3.bar(timestamps, light_percentages, color=colors_list, alpha=0.7, label='Light Level')
    ax3.set_xlabel('เวลา (ลำดับการวัด)')
    ax3.set_ylabel('ระดับแสง (%)')
    ax3.set_title('ระดับแสงที่วัดได้ (แบ่งตามสี)')
    ax3.grid(True, alpha=0.3)
    ax3.set_ylim(0, 105)
    
    # เพิ่ม legend สำหรับสี
    from matplotlib.patches import Patch
    legend_elements = [Patch(facecolor='red', label='มืด'),
                      Patch(facecolor='orange', label='แสงน้อย'),
                      Patch(facecolor='yellow', label='แสงปานกลาง'),
                      Patch(facecolor='green', label='แสงจ้า')]
    ax3.legend(handles=legend_elements, loc='upper right')
    
    plt.tight_layout()
    plt.show()
    
    # แสดงสถิติ
    print("\n" + "=" * 50)
    print("สถิติการทดลอง")
    print("=" * 50)
    print(f"ค่า ADC ต่ำสุด: {min(adc_values)} (สภาวะมืด)")
    print(f"ค่า ADC สูงสุด: {max(adc_values)} (สภาวะแสงจ้า)")
    print(f"แรงดันต่ำสุด: {min(voltages):.2f}V")
    print(f"แรงดันสูงสุด: {max(voltages):.2f}V")
    print(f"ช่วงความแตกต่าง ADC: {max(adc_values) - min(adc_values)}")

def analyze_light_sensitivity():
    """วิเคราะห์ความไวของเซนเซอร์แสง"""
    
    ldr_sim = LDR_Simulator()
    
    print("\n" + "=" * 50)
    print("การวิเคราะห์ความไวของเซนเซอร์")
    print("=" * 50)
    
    # สุ่มข้อมูลสำหรับแต่ละสภาวะ
    conditions = ['มืด', 'แสงน้อย', 'แสงปานกลาง', 'แสงจ้า']
    
    for condition in conditions:
        readings = []
        for _ in range(10):  # อ่านค่า 10 ครั้งต่อสภาวะ
            adc_value, voltage, light_level, status = ldr_sim.simulate_light_reading(condition)
            readings.append(adc_value)
        
        mean_val = np.mean(readings)
        std_val = np.std(readings)
        
        print(f"สภาวะ {condition:12}: Mean ADC = {mean_val:7.1f}, Std = {std_val:5.1f}")

if __name__ == "__main__":
    # รันการทดลอง
    adc_values, voltages, light_percentages, statuses = run_ldr_experiment()
    
    # วิเคราะห์ความไว
    analyze_light_sensitivity()
    
    print("\n" + "=" * 50)
    print("การทดลองเสร็จสิ้น")
    print("=" * 50)
    print("ข้อสรุป:")
    print("1. LDR สามารถแยกสภาวะแสงได้ 4 ระดับ")
    print("2. ค่า ADC มีช่วงกว้างเพียงพอสำหรับการแยกแยะ")
    print("3. เหมาะสำหรับการควบคุมแสงอัตโนมัติ")
    print("4. ต้องมีการปรับเทียบสำหรับสภาพแวดล้อมจริง")