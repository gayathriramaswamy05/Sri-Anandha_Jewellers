import os
base = 'c:/Users/GAYATHRI RAMASWAMY/OneDrive/Desktop/Sri_Anandha_Jewellers/static/images'
files = ['temple-necklace.jpg', 'kasu-mala.jpg', 'mango-mala.jpg', 'temple-jhumka.jpg', 'gold-bangles.jpg', 'oddiyanam.jpg', 'vanki.jpg', 'nethi-chutti.jpg']
for f in files:
    p = os.path.join(base, f)
    print(f"{'EXISTS' if os.path.exists(p) else 'MISSING'}: {f}")