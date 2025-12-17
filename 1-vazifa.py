set1 = {1, 2, 3, 4, 5, 6}
set2 = {4, 5, 6, 7, 8, 9}

umumiy_yigindi = sum(set1 & set2)      
faqat1_yigindi = sum(set1 - set2)      

natija = umumiy_yigindi - faqat1_yigindi
print(natija)
