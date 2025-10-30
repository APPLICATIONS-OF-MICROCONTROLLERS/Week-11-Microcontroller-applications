"""
ไฟล์ทดสอบการทดลองทั้งหมด
Quick Test Runner for All Experiments
"""

def test_experiment_1():
    """ทดสอบการทดลองที่ 1"""
    print("🧪 ทดสอบการทดลองที่ 1: Potentiometer ADC")
    try:
        import experiment1_potentiometer
        print("✅ โหลดไฟล์สำเร็จ")
        
        # ทดสอบ class
        adc_sim = experiment1_potentiometer.ESP32_ADC_Simulator()
        adc_val, voltage, percent = adc_sim.simulate_potentiometer_reading(50)
        print(f"✅ ทดสอบการอ่านค่า: ADC={adc_val}, V={voltage:.2f}, %={percent}")
        
        return True
    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาด: {e}")
        return False

def test_experiment_2():
    """ทดสอบการทดลองที่ 2"""
    print("\n🧪 ทดสอบการทดลองที่ 2: LDR Light Sensor")
    try:
        import experiment2_ldr_sensor
        print("✅ โหลดไฟล์สำเร็จ")
        
        # ทดสอบ class
        ldr_sim = experiment2_ldr_sensor.LDR_Simulator()
        adc_val, voltage, light_percent, status = ldr_sim.simulate_light_reading('แสงปานกลาง')
        print(f"✅ ทดสอบการอ่านค่า: ADC={adc_val}, V={voltage:.2f}, Light={light_percent:.1f}%, Status={status}")
        
        return True
    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาด: {e}")
        return False

def test_experiment_3():
    """ทดสอบการทดลองที่ 3"""
    print("\n🧪 ทดสอบการทดลองที่ 3: Enhanced ADC")
    try:
        import experiment3_enhanced_adc
        print("✅ โหลดไฟล์สำเร็จ")
        
        # ทดสอบ class
        enhanced_adc = experiment3_enhanced_adc.EnhancedADC_Simulator()
        raw_val = enhanced_adc.read_raw_adc(2048)
        oversampled_val = enhanced_adc.read_oversampled_adc(2048, samples=10)
        filtered_val = enhanced_adc.moving_average_filter(oversampled_val)
        
        print(f"✅ ทดสอบการอ่านค่า:")
        print(f"   Raw: {raw_val}")
        print(f"   Oversampled: {oversampled_val:.1f}")
        print(f"   Filtered: {filtered_val:.1f}")
        
        return True
    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาด: {e}")
        return False

def check_dependencies():
    """ตรวจสอบ dependencies"""
    print("🔍 ตรวจสอบ Dependencies...")
    
    try:
        import numpy
        print("✅ numpy: OK")
    except ImportError:
        print("❌ numpy: ไม่พบ - ติดตั้งด้วย: pip install numpy")
        return False
    
    try:
        import matplotlib
        print("✅ matplotlib: OK")
    except ImportError:
        print("❌ matplotlib: ไม่พบ - ติดตั้งด้วย: pip install matplotlib")
        return False
    
    return True

def main():
    """ฟังก์ชันหลัก"""
    print("🚀 การทดสอบไฟล์การทดลอง ESP32 ADC")
    print("=" * 50)
    
    # ตรวจสอบ dependencies
    if not check_dependencies():
        print("\n❌ กรุณาติดตั้ง dependencies ก่อนใช้งาน")
        return
    
    # ทดสอบแต่ละการทดลอง
    results = []
    results.append(test_experiment_1())
    results.append(test_experiment_2())
    results.append(test_experiment_3())
    
    # สรุปผล
    print("\n" + "=" * 50)
    print("📊 สรุปผลการทดสอบ")
    print("=" * 50)
    
    experiments = [
        "การทดลองที่ 1: Potentiometer ADC",
        "การทดลองที่ 2: LDR Light Sensor", 
        "การทดลองที่ 3: Enhanced ADC"
    ]
    
    for i, (exp_name, result) in enumerate(zip(experiments, results)):
        status = "✅ ผ่าน" if result else "❌ ไม่ผ่าน"
        print(f"{i+1}. {exp_name}: {status}")
    
    success_count = sum(results)
    print(f"\n🎯 ผลรวม: {success_count}/{len(results)} การทดลองพร้อมใช้งาน")
    
    if success_count == len(results):
        print("\n🎉 ทุกการทดลองพร้อมใช้งาน!")
        print("🚀 รันด้วยคำสั่ง: python run_experiments.py")
    else:
        print("\n⚠ มีการทดลองที่ไม่สามารถใช้งานได้")
        print("🔧 กรุณาตรวจสอบและแก้ไขข้อผิดพลาด")

if __name__ == "__main__":
    main()