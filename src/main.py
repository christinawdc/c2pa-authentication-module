from c2pa_checker import check_c2pa

file_path = input("Enter path to image or video file: ")

result = check_c2pa(file_path)

print("\n--- C2PA FORENSIC ANALYSIS ---")

for key, value in result.items():
    print(f"{key}: {value}")
