def calculate_bonus(matches, mmr):
    """Tính toán tiền thưởng RP dựa trên số trận và MMR."""
    return (matches * 10) + (int(mmr) * 0.5)

def process_bonus_system(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in player_records:
        try:
            # Giải nén dữ liệu
            name = record[0]
            matches = record[1]
            mmr = record[2]
            
            bonus_rp = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {name} nhận được {bonus_rp} RP")
            
        except IndexError:
            print(f"{record[0] if len(record) > 0 else 'Unknown'}: Lỗi - Hồ sơ bị thiếu thông tin!")
            
        except ValueError:
            print(f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            
        # Vòng lặp sẽ tự động chạy tiếp nhờ cấu trúc try-except

# Dữ liệu API
data = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A"),
    ("Bin", 200, 3000)
]

# Chạy hệ thống
process_bonus_system(data)
