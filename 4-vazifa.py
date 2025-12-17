ali = {"Toshkent", "Samarqand", "Buxoro", "Andijon"}
vali = {"Toshkent", "Farg'ona", "Buxoro", "Xiva"}

ikkalasi_borgan = ali & vali
faqat_ali = ali - vali

print("Ikkalasi ham borgan:", ", ".join(sorted(ikkalasi_borgan)))
print("Faqat Ali borgan:", ", ".join(sorted(faqat_ali)))
