from trueup import manifest

m = manifest.read("data/raw_manifest.json")
m["member_register.xlsx"] = "0" * 64
manifest.write(m, "data/test_manifest.json")
print("test manifest with the register tampered")
