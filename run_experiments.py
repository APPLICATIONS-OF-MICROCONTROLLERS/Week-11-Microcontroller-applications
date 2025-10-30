# ไฟล์รันการทดลองทั้งหมด
# Main Runner for All ESP32 ADC Experiments

import sys
import os

def install_requirements():
    """ติดตั้ง packages ที่จำเป็น"""
    try:
        import numpy
        import matplotlib
        print("✓ Packages ที่จำเป็นถูกติดตั้งแล้ว")
        return True
    except ImportError:
        print("⚠ กำลังติดตั้ง packages ที่จำเป็น...")
        os.system("pip install numpy matplotlib")
        print("✓ ติดตั้งเสร็จสิ้น")
        return True

def show_menu():
    """แสดงเมนูการทดลอง"""
    print("\n" + "=" * 60)
    print("การทดลอง ESP32 ADC - ใบงานที่ 11")
    print("=" * 60)
    print("เลือกการทดลองที่ต้องการรัน:")
    print("1. การทดลองที่ 1: Potentiometer ADC")
    print("2. การทดลองที่ 2: LDR Light Sensor")
    print("3. การทดลองที่ 3: Enhanced ADC with Filtering")
    print("4. รันการทดลองทั้งหมด")
    print("5. แสดงข้อมูลทฤษฎี")
    print("0. ออกจากโปรแกรม")
    print("-" * 60)

def show_theory():
    """แสดงข้อมูลทฤษฎี ADC"""
    print("\n" + "=" * 60)
    print("ทฤษฎี ADC (Analog-to-Digital Converter)")
    print("=" * 60)
    
    print("\n1. ADC คืออะไร?")
    print("   - วงจรแปลงสัญญาณแอนะล็อก (ต่อเนื่อง) เป็นดิจิทัล (ไม่ต่อเนื่อง)")
    print("   - ช่วยให้ไมโครคอนโทรลเลอร์ประมวลผลสัญญาณแอนะล็อกได้")
    
    print("\n2. กระบวนการ ADC:")
    print("   - Sampling: การดึงตัวอย่างสัญญาณ")
    print("   - Quantization: การแบ่งระดับแรงดัน")
    print("   - Encoding: การแปลงเป็นตัวเลขฐานสอง")
    
    print("\n3. คุณสมบัติสำคัญ:")
    print("   - Resolution: 12-bit = 4096 ระดับ (ESP32)")
    print("   - Reference Voltage: 3.3V (ESP32)")
    print("   - Sampling Rate: ความเร็วในการสุ่ม")
    
    print("\n4. การคำนวณ:")
    print("   - ADC Value = (Voltage / Vref) × (2^Resolution - 1)")
    print("   - Voltage = (ADC Value / (2^Resolution - 1)) × Vref")
    print("   - สำหรับ ESP32: Voltage = (ADC / 4095) × 3.3")
    
    print("\n5. เทคนิคปรับปรุงความแม่นยำ:")
    print("   - Oversampling: อ่านหลายครั้งแล้วเฉลี่ย")
    print("   - Filtering: กรองสัญญาณรบกวน")
    print("   - Calibration: ปรับค่า offset และ gain")

def run_experiment_1():
    """รันการทดลองที่ 1"""
    try:
        from experiment1_potentiometer import run_potentiometer_experiment
        print("\n🔬 กำลังรันการทดลองที่ 1: Potentiometer ADC")
        run_potentiometer_experiment()
    except ImportError as e:
        print(f"❌ ไม่สามารถโหลดการทดลองที่ 1: {e}")
    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาดในการทดลองที่ 1: {e}")

def run_experiment_2():
    """รันการทดลองที่ 2"""
    try:
        from experiment2_ldr_sensor import run_ldr_experiment
        print("\n🔬 กำลังรันการทดลองที่ 2: LDR Light Sensor")
        run_ldr_experiment()
    except ImportError as e:
        print(f"❌ ไม่สามารถโหลดการทดลองที่ 2: {e}")
    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาดในการทดลองที่ 2: {e}")

def run_experiment_3():
    """รันการทดลองที่ 3"""
    try:
        from experiment3_enhanced_adc import run_enhanced_adc_experiment
        print("\n🔬 กำลังรันการทดลองที่ 3: Enhanced ADC")
        run_enhanced_adc_experiment()
    except ImportError as e:
        print(f"❌ ไม่สามารถโหลดการทดลองที่ 3: {e}")
    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาดในการทดลองที่ 3: {e}")

def run_all_experiments():
    """รันการทดลองทั้งหมด"""
    print("\n🚀 กำลังรันการทดลองทั้งหมด...")
    
    print("\n" + "="*60)
    run_experiment_1()
    
    print("\n" + "="*60)
    run_experiment_2()
    
    print("\n" + "="*60)
    run_experiment_3()
    
    print("\n✅ รันการทดลองทั้งหมดเสร็จสิ้น!")

def main():
    """ฟังก์ชันหลัก"""
    
    # ตรวจสอบและติดตั้ง packages
    if not install_requirements():
        print("❌ ไม่สามารถติดตั้ง packages ที่จำเป็น")
        return
    
    print("🎯 ยินดีต้อนรับสู่การทดลอง ESP32 ADC")
    print("📚 ใบงานที่ 11: การแปลงสัญญาณแอนะล็อกเป็นดิจิทัล")
    
    while True:
        show_menu()
        
        try:
            choice = input("\nเลือกตัวเลข (0-5): ").strip()
            
            if choice == '0':
                print("\n👋 ขอบคุณที่ใช้โปรแกรม!")
                break
                
            elif choice == '1':
                run_experiment_1()
                
            elif choice == '2':
                run_experiment_2()
                
            elif choice == '3':
                run_experiment_3()
                
            elif choice == '4':
                run_all_experiments()
                
            elif choice == '5':
                show_theory()
                
            else:
                print("❌ กรุณาเลือกตัวเลข 0-5 เท่านั้น")
                
        except KeyboardInterrupt:
            print("\n\n👋 ขอบคุณที่ใช้โปรแกรม!")
            break
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")
        
        input("\n🔄 กด Enter เพื่อดำเนินการต่อ...")

if __name__ == "__main__":
    main()