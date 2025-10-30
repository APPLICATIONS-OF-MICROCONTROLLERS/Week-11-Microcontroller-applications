# การทดลองที่ 1: การอ่านค่า Potentiometer ด้วย ESP32 ADC
# Potentiometer ADC Reading Simulation

import numpy as np
import matplotlib.pyplot as plt
import time
from datetime import datetime

class ESP32_ADC_Simulator:
    """จำลองการทำงานของ ADC ใน ESP32"""
    
    def __init__(self):
        self.resolution = 12  # 12-bit ADC
        self.max_value = 2**self.resolution - 1  # 4095
        self.vref = 3.3  # Reference voltage
        self.attenuation = 11  # 11dB attenuation
        
    def simulate_potentiometer_reading(self, position_percent):
        """
        จำลองการอ่านค่า Potentiometer
        
        Args:
            position_percent (float): ตำแหน่งของ potentiometer (0-100%)
            
        Returns:
            tuple: (adc_value, voltage, percentage)
        """
        # คำนวณค่า ADC จาก position
        ideal_adc = int((position_percent / 100.0) * self.max_value)
        
        # เพิ่ม noise แบบสุ่ม (±10 counts) เพื่อจำลองความไม่แม่นยำจริง
        noise = np.random.randint(-10, 11)
        actual_adc = max(0, min(self.max_value, ideal_adc + noise))
        
        # แปลงเป็นแรงดัน
        voltage = (actual_adc / self.max_value) * self.vref
        
        return actual_adc, voltage, position_percent

def run_potentiometer_experiment():
    """รันการทดลอง Potentiometer"""
    
    # สร้าง simulator
    adc_sim = ESP32_ADC_Simulator()
    
    print("=" * 50)
    print("การทดลองที่ 1: การอ่านค่า Potentiometer")
    print("=" * 50)
    print("eFuse Two Point: ไม่รองรับ")
    print("eFuse Vref: ไม่รองรับ") 
    print("ใช้การปรับเทียบแบบ Default Vref")
    print("ทดสอบ ADC Potentiometer ของ ESP32")
    print("Pin: GPIO34 (ADC1_CH6)")
    print("ช่วง: 0-3.3V")
    print("ความละเอียด: 12-bit (0-4095)")
    print("Attenuation: 11dB")
    print("-" * 50)
    
    # จำลองการหมุน Potentiometer ในตำแหน่งต่างๆ
    positions = [0, 12.5, 25, 37.5, 50, 62.5, 75, 87.5, 100]
    
    # เก็บข้อมูลสำหรับการพล็อต
    adc_values = []
    voltages = []
    percentages = []
    
    for i, pos in enumerate(positions):
        adc_value, voltage, percentage = adc_sim.simulate_potentiometer_reading(pos)
        
        # เก็บข้อมูล
        adc_values.append(adc_value)
        voltages.append(voltage)
        percentages.append(percentage)
        
        print(f"[{datetime.now().strftime('%H:%M:%S')}] ADC_POT: ค่า ADC: {adc_value:4d} | แรงดัน: {voltage:.2f}V | เปอร์เซ็นต์: {percentage:5.1f}%")
        
        if i < len(positions) - 1:
            time.sleep(0.5)  # จำลองการหน่วงเวลา
    
    # สร้างกราฟแสดงผล
    create_potentiometer_plot(percentages, adc_values, voltages)
    
    return adc_values, voltages, percentages

def create_potentiometer_plot(percentages, adc_values, voltages):
    """สร้างกราฟแสดงผลการทดลอง Potentiometer"""
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
    
    # กราฟ ADC Value vs Position
    ax1.plot(percentages, adc_values, 'bo-', linewidth=2, markersize=8, label='ADC Reading')
    ax1.set_xlabel('ตำแหน่ง Potentiometer (%)')
    ax1.set_ylabel('ค่า ADC')
    ax1.set_title('ความสัมพันธ์ระหว่างตำแหน่ง Potentiometer และค่า ADC')
    ax1.grid(True, alpha=0.3)
    ax1.legend()
    ax1.set_ylim(0, 4200)
    
    # กราฟ Voltage vs Position
    ax2.plot(percentages, voltages, 'ro-', linewidth=2, markersize=8, label='Voltage Reading')
    ax2.set_xlabel('ตำแหน่ง Potentiometer (%)')
    ax2.set_ylabel('แรงดัน (V)')
    ax2.set_title('ความสัมพันธ์ระหว่างตำแหน่ง Potentiometer และแรงดัน')
    ax2.grid(True, alpha=0.3)
    ax2.legend()
    ax2.set_ylim(0, 3.5)
    
    plt.tight_layout()
    plt.show()
    
    # แสดงสถิติ
    print("\n" + "=" * 50)
    print("สถิติการทดลอง")
    print("=" * 50)
    print(f"ค่า ADC ต่ำสุด: {min(adc_values)}")
    print(f"ค่า ADC สูงสุด: {max(adc_values)}")
    print(f"แรงดันต่ำสุด: {min(voltages):.2f}V")
    print(f"แรงดันสูงสุด: {max(voltages):.2f}V")
    print(f"ความเป็นเส้นตรง (Linearity): {np.corrcoef(percentages, adc_values)[0,1]:.4f}")

if __name__ == "__main__":
    # รันการทดลอง
    adc_values, voltages, percentages = run_potentiometer_experiment()
    
    print("\n" + "=" * 50)
    print("การทดลองเสร็จสิ้น")
    print("=" * 50)
    print("ข้อสรุป:")
    print("1. ADC ของ ESP32 สามารถอ่านค่า Potentiometer ได้แม่นยำ")
    print("2. ความสัมพันธ์ระหว่างตำแหน่งและค่า ADC เป็นเส้นตรง")
    print("3. มี noise เล็กน้อยซึ่งเป็นเรื่องปกติ")
    print("4. เหมาะสำหรับการควบคุมระบบต่างๆ")