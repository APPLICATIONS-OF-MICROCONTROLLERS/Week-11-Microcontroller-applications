# การทดลองที่ 3: การปรับปรุงความแม่นยำของ ADC
# Enhanced ADC with Oversampling and Moving Average Filter

import numpy as np
import matplotlib.pyplot as plt
import time
from datetime import datetime

class EnhancedADC_Simulator:
    """จำลองการทำงานของ ADC แบบปรับปรุงความแม่นยำ"""
    
    def __init__(self, filter_size=10):
        self.adc_max = 4095  # 12-bit ADC
        self.vref = 3.3      # Reference voltage
        self.filter_size = filter_size
        self.filter_buffer = []
        
    def read_raw_adc(self, target_value, noise_level=50):
        """
        อ่านค่า ADC แบบปกติ (มี noise มาก)
        
        Args:
            target_value (int): ค่าเป้าหมายที่ต้องการวัด
            noise_level (int): ระดับ noise (±noise_level)
            
        Returns:
            int: ค่า ADC ที่อ่านได้
        """
        noise = np.random.randint(-noise_level, noise_level + 1)
        return max(0, min(self.adc_max, target_value + noise))
    
    def read_oversampled_adc(self, target_value, samples=100, noise_level=30):
        """
        อ่านค่า ADC ด้วยเทคนิค Oversampling
        
        Args:
            target_value (int): ค่าเป้าหมายที่ต้องการวัด
            samples (int): จำนวนครั้งในการ oversample
            noise_level (int): ระดับ noise (ลดลงเพราะ oversampling)
            
        Returns:
            float: ค่า ADC เฉลี่ยจาก oversampling
        """
        readings = []
        for _ in range(samples):
            noise = np.random.randint(-noise_level, noise_level + 1)
            reading = max(0, min(self.adc_max, target_value + noise))
            readings.append(reading)
        return np.mean(readings)
    
    def moving_average_filter(self, new_value):
        """
        Moving Average Filter
        
        Args:
            new_value (float): ค่าใหม่ที่จะเพิ่มเข้าไปในตัวกรอง
            
        Returns:
            float: ค่าที่ผ่านตัวกรองแล้ว
        """
        self.filter_buffer.append(new_value)
        if len(self.filter_buffer) > self.filter_size:
            self.filter_buffer.pop(0)
        return np.mean(self.filter_buffer)
    
    def reset_filter(self):
        """รีเซ็ตตัวกรอง"""
        self.filter_buffer = []

def run_enhanced_adc_experiment():
    """รันการทดลองเปรียบเทียบเทคนิค ADC"""
    
    enhanced_adc = EnhancedADC_Simulator(filter_size=10)
    
    print("=" * 60)
    print("การทดลองที่ 3: การปรับปรุงความแม่นยำ ADC")
    print("=" * 60)
    print("ทดสอบการปรับปรุงความแม่นยำ ADC")
    print("เทคนิค: Oversampling + Moving Average Filter")
    print("Pin: GPIO34 (ADC1_CH6)")
    print("Oversamples: 100, Filter Size: 10")
    print("-" * 60)
    
    # ค่าเป้าหมาย (จำลองว่า potentiometer อยู่ที่ตำแหน่งคงที่)
    target_adc = 2048  # ตำแหน่งกึ่งกลาง
    
    # เก็บข้อมูลสำหรับการวิเคราะห์
    raw_readings = []
    oversampled_readings = []
    filtered_readings = []
    
    print(f"ค่าเป้าหมาย: {target_adc} ADC counts ({(target_adc/4095)*3.3:.3f}V)")
    print("-" * 60)
    
    # ทำการทดลอง 20 ครั้ง
    for i in range(20):
        # อ่านค่าแบบต่างๆ
        raw_value = enhanced_adc.read_raw_adc(target_adc)
        oversampled_value = enhanced_adc.read_oversampled_adc(target_adc)
        filtered_value = enhanced_adc.moving_average_filter(oversampled_value)
        
        # เก็บข้อมูล
        raw_readings.append(raw_value)
        oversampled_readings.append(oversampled_value)
        filtered_readings.append(filtered_value)
        
        # แปลงเป็นแรงดัน
        raw_voltage = (raw_value / 4095.0) * 3.3
        oversampled_voltage = (oversampled_value / 4095.0) * 3.3
        filtered_voltage = (filtered_value / 4095.0) * 3.3
        
        print(f"รอบที่ {i+1:2d}: Raw: {raw_value:4d} ({raw_voltage:.3f}V) | " +
              f"Oversampled: {oversampled_value:6.1f} ({oversampled_voltage:.3f}V) | " +
              f"Filtered: {filtered_value:6.1f} ({filtered_voltage:.3f}V)")
        
        time.sleep(0.2)  # จำลองการหน่วงเวลา
    
    # สร้างกราฟเปรียบเทียบ
    create_enhanced_adc_plot(raw_readings, oversampled_readings, filtered_readings, target_adc)
    
    # วิเคราะห์ผล
    analyze_adc_performance(raw_readings, oversampled_readings, filtered_readings, target_adc)
    
    return raw_readings, oversampled_readings, filtered_readings

def create_enhanced_adc_plot(raw_readings, oversampled_readings, filtered_readings, target_adc):
    """สร้างกราฟเปรียบเทียบเทคนิค ADC"""
    
    samples = range(len(raw_readings))
    
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
    
    # กราฟ Raw ADC
    ax1.plot(samples, raw_readings, 'r-', alpha=0.7, linewidth=1, label='Raw ADC')
    ax1.axhline(y=target_adc, color='black', linestyle='--', alpha=0.5, label='Target')
    ax1.set_title('Raw ADC Reading (มี noise มาก)')
    ax1.set_ylabel('ค่า ADC')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax1.set_ylim(target_adc - 100, target_adc + 100)
    
    # กราฟ Oversampled ADC
    ax2.plot(samples, oversampled_readings, 'b-', alpha=0.7, linewidth=2, label='Oversampled')
    ax2.axhline(y=target_adc, color='black', linestyle='--', alpha=0.5, label='Target')
    ax2.set_title('Oversampled ADC (noise ลดลง)')
    ax2.set_ylabel('ค่า ADC')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    ax2.set_ylim(target_adc - 100, target_adc + 100)
    
    # กราฟ Filtered ADC
    ax3.plot(samples, filtered_readings, 'g-', linewidth=3, label='Filtered')
    ax3.axhline(y=target_adc, color='black', linestyle='--', alpha=0.5, label='Target')
    ax3.set_title('Moving Average Filtered (เสถียรสุด)')
    ax3.set_xlabel('หมายเลขตัวอย่าง')
    ax3.set_ylabel('ค่า ADC')
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    ax3.set_ylim(target_adc - 100, target_adc + 100)
    
    # กราฟรวม
    ax4.plot(samples, raw_readings, 'r-', alpha=0.5, linewidth=1, label='Raw')
    ax4.plot(samples, oversampled_readings, 'b-', alpha=0.7, linewidth=2, label='Oversampled') 
    ax4.plot(samples, filtered_readings, 'g-', linewidth=3, label='Filtered')
    ax4.axhline(y=target_adc, color='black', linestyle='--', alpha=0.5, label='Target')
    ax4.set_title('เปรียบเทียบทั้งหมด')
    ax4.set_xlabel('หมายเลขตัวอย่าง')
    ax4.set_ylabel('ค่า ADC')
    ax4.legend()
    ax4.grid(True, alpha=0.3)
    ax4.set_ylim(target_adc - 100, target_adc + 100)
    
    plt.tight_layout()
    plt.show()

def analyze_adc_performance(raw_readings, oversampled_readings, filtered_readings, target_adc):
    """วิเคราะห์ประสิทธิภาพของเทคนิค ADC ต่างๆ"""
    
    print("\n" + "=" * 60)
    print("การวิเคราะห์ประสิทธิภาพ")
    print("=" * 60)
    
    # คำนวณสถิติ
    raw_mean = np.mean(raw_readings)
    raw_std = np.std(raw_readings)
    raw_error = abs(raw_mean - target_adc)
    
    oversampled_mean = np.mean(oversampled_readings)
    oversampled_std = np.std(oversampled_readings)
    oversampled_error = abs(oversampled_mean - target_adc)
    
    filtered_mean = np.mean(filtered_readings)
    filtered_std = np.std(filtered_readings)
    filtered_error = abs(filtered_mean - target_adc)
    
    print(f"{'เทคนิค':15} {'Mean':>8} {'Std':>8} {'Error':>8} {'SNR (dB)':>10}")
    print("-" * 60)
    print(f"{'Target':15} {target_adc:8.1f} {0:8.1f} {0:8.1f} {'∞':>10}")
    print(f"{'Raw ADC':15} {raw_mean:8.1f} {raw_std:8.1f} {raw_error:8.1f} {20*np.log10(raw_mean/raw_std):10.1f}")
    print(f"{'Oversampled':15} {oversampled_mean:8.1f} {oversampled_std:8.1f} {oversampled_error:8.1f} {20*np.log10(oversampled_mean/oversampled_std):10.1f}")
    print(f"{'Filtered':15} {filtered_mean:8.1f} {filtered_std:8.1f} {filtered_error:8.1f} {20*np.log10(filtered_mean/filtered_std):10.1f}")
    
    # คำนวณการปรับปรุง
    noise_reduction_oversampling = (raw_std - oversampled_std) / raw_std * 100
    noise_reduction_filtering = (raw_std - filtered_std) / raw_std * 100
    
    print("\n" + "=" * 60)
    print("การปรับปรุงประสิทธิภาพ")
    print("=" * 60)
    print(f"การลด noise ด้วย Oversampling: {noise_reduction_oversampling:.1f}%")
    print(f"การลด noise ด้วย Filtering:    {noise_reduction_filtering:.1f}%")
    print(f"การปรับปรุงความแม่นยำรวม:       {filtered_error/raw_error*100:.1f}% ของ error เดิม")

def demonstrate_different_filter_sizes():
    """แสดงผลของขนาดตัวกรองที่แตกต่างกัน"""
    
    print("\n" + "=" * 60)
    print("การทดสอบขนาดตัวกรองที่แตกต่างกัน")
    print("=" * 60)
    
    target_adc = 2048
    filter_sizes = [3, 5, 10, 20]
    
    for filter_size in filter_sizes:
        enhanced_adc = EnhancedADC_Simulator(filter_size=filter_size)
        
        filtered_readings = []
        for _ in range(30):
            oversampled_value = enhanced_adc.read_oversampled_adc(target_adc)
            filtered_value = enhanced_adc.moving_average_filter(oversampled_value)
            filtered_readings.append(filtered_value)
        
        std_val = np.std(filtered_readings)
        mean_val = np.mean(filtered_readings)
        error = abs(mean_val - target_adc)
        
        print(f"Filter Size {filter_size:2d}: Std = {std_val:5.2f}, Error = {error:5.2f}")

if __name__ == "__main__":
    # รันการทดลอง
    raw_readings, oversampled_readings, filtered_readings = run_enhanced_adc_experiment()
    
    # ทดสอบขนาดตัวกรองต่างๆ
    demonstrate_different_filter_sizes()
    
    print("\n" + "=" * 60)
    print("ข้อสรุปการทดลอง")
    print("=" * 60)
    print("1. Raw ADC มี noise มากและไม่เสถียร")
    print("2. Oversampling ช่วยลด noise ได้อย่างมีนัยสำคัญ")
    print("3. Moving Average Filter ทำให้สัญญาณเรียบและเสถียร")
    print("4. การรวมเทคนิคทั้งสองให้ผลลัพธ์ที่ดีที่สุด")
    print("5. ขนาดตัวกรองส่งผลต่อความเรียบและเวลาตอบสนอง")
    print("\nคำแนะนำสำหรับการใช้งานจริง:")
    print("- ใช้ oversampling 50-100 ตัวอย่าง")
    print("- ใช้ moving average filter ขนาด 5-20")
    print("- ปรับค่าตามความต้องการความแม่นยำและเวลาตอบสนอง")