"""
Converts your downloaded multi-band GeoTIFFs into base64 strings ready to
paste into the SUKHEKI_B64 / JALALPUR_B64 constants in the website HTML.

Usage:
    python3 tif_to_base64.py sukheki_multiband.tif sukheki_b64.txt
    python3 tif_to_base64.py jalalpur_multiband.tif jalalpur_b64.txt

Then open each .txt file, copy its full contents, and paste it between the
quotes of SUKHEKI_B64 = "..." / JALALPUR_B64 = "..." in the HTML file.
"""
import sys
import base64

def main():
    if len(sys.argv) != 3:
        print("Usage: python3 tif_to_base64.py <input.tif> <output.txt>")
        sys.exit(1)

    in_path, out_path = sys.argv[1], sys.argv[2]

    with open(in_path, "rb") as f:
        data = f.read()

    b64 = base64.b64encode(data).decode("ascii")

    with open(out_path, "w") as f:
        f.write(b64)

    size_kb = len(data) / 1024
    b64_kb = len(b64) / 1024
    print(f"Input:  {in_path} ({size_kb:.1f} KB)")
    print(f"Output: {out_path} ({b64_kb:.1f} KB as base64)")
    print("Copy the contents of the output file into the HTML.")

if __name__ == "__main__":
    main()