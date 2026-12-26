awk -f sizes.awk moons.txt > sizes.out
cc -o leap leap.c rule.c                 # label::ln:build[]
./leap 1900 1996 2000 2100 > leap.out    # label::ln:run[]
python3 moon.py 1912-04-14 1944-06-06 > moon.out
