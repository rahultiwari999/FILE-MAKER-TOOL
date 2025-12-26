import os
import shutil

# --- User se input lena ---
print("Excel File Copy Karne ka Program (Updated Version)")
print("--------------------------------------------------")
print("TIP: Aap Excel file ko is command prompt window mein 'drag karke drop' kar sakte hain.")
print("Yeh sabse aasaan tarika hai. Bas file ko uthakar is black window mein rakhiye.")
print("--------------------------------------------------")

# Yahan user apni file ka pura path daalega
source_file_path = input("Excel file ka path yahan dijiye: ")

# --- Path ko sahi format mein convert karna (Windows ke liye) ---
# Ye line path ko automatically sahi kar dega, jaise \ ko \\ kar dega.
normalized_path = os.path.normpath(source_file_path)

print(f"\nCheck kar rahe hain is path ko: {normalized_path}")

# --- File ka path check karna ---
if os.path.exists(normalized_path) and os.path.isfile(normalized_path):
    # Agar file exist karti hai toh aage badho
    print("✅ File mil gayi! Ab copies banaye ja rahe hain...")

    # Output folder ka naam
    output_dir = "output_files"

    # Agar folder nahi hai toh banao, warna ignore karo
    os.makedirs(output_dir, exist_ok=True)
    print(f"'{output_dir}' naam ka folder taiyar hai ya already tha.")

    # Files banane ka loop
    for i in range(1000, 1140):
        # Naya file name banane ke liye (IMAGE01000, IMAGE01001, ...)
        new_filename = f"IMAGE{i:05d}.xlsx"

        # Naye file ka poora path
        output_path = os.path.join(output_dir, new_filename)

        # File copy karo
        shutil.copy2(normalized_path, output_path)

    print("\n---------------------------------")
    print("🎉 Kaam successfully poora ho gaya!")
    print(f"📁 Sari 140 files aapke '{output_dir}' folder mein save ho gayi hain.")
    print("---------------------------------")

else:
    # Agar file path galat hai toh error message
    print("\n❌ ERROR: Aapne jo path diya hai woh file exist nahi karti.")
    print(f"Humne ye path check kiya tha: '{normalized_path}'")
    print("Kripya yeh check kijiye:")
    print("1. Kya file ka naam aur extension (.xlsx) sahi hai?")
    print("2. Koi spelling mistake toh nahi hai?")
    print("3. Kya file wahi hai jahan aap keh rahe hain?")
    print("Aasani ke liye, file ko command prompt mein drag karke drop kar dijiye.")
