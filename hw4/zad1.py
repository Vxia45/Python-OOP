
class TV:
    def __init__(self, brand, model, price, color, manifacture_year):
        self.tv_brand = brand
        self.tv_model = model
        self.tv_price = price
        self.tv_color = color
        self.tv_year = manifacture_year
    
    def __str__(self):
        return f'{self.tv_brand} {self.tv_model} {self.tv_price} {self.tv_year} {self.tv_color}' 
    
    def discount (self):
        if self.tv_year >=2015 and self.tv_year<=2020:
            tv_price = self.tv_price * 0.05
        elif self.tv_year<2015:
            tv_price = tv_price * 0.15
        else:
            print('no discount!!!')

tv1 = TV('Nokia', '15proben', 2400.50 , 'black', 2024) 
tv2 = TV('LG', '132555Max',1100.50 , 'black', 2018) 
tv3 =TV('Samsung', 'smp22',2100.50 , 'white', 2024) 
tv4 =TV('area', 'basel2',500.50 , 'black', 2010)
tv5 = TV('Samsung', 's20Ultra',1400.50 , 'black', 2022) 
tv = [tv1, tv2, tv3, tv5, tv4]
print('spisyk nachalen s televizori: ')

for x in tv:
    print(x)
    
    def delete_by_brand(tv, brand, color):
        list_deleting = [t for t in tv if t.tv_brand == brand and t.tv_color==color] 
        for t in list_deleting:
            tv.remove(t)
delete_by_brand(tv, 'LG', 'black')
print('\nafter deleting ')
for t in tv:
    print(t)
    
    def cheapest_tv (tv, manifacture_year) :
        new_list=[]
        for t in tv:
            if t.tv_year == manifacture_year:
                new_list.append(t)
        new_list.sort(key = lambda x:x.tv_price) 
        return new_list [0]
    
ttv1 = cheapest_tv (tv, 2024)

print('\ncheapest tv - ',ttv1)

def sort_by_price(tv):
    tv.sort(key = lambda x:x.tv_price, reverse = True)

print('\nafter sorting: ')
for b in tv:
    print(b)
sort_by_price (tv)

def search_by_brand_price (brand, price):
    new_list=[]
    for p in tv:
        if p.tv_brand == brand and p.tv_price<price: 
            new_list.append(p)
        return new_list
list1 = search_by_brand_price ('Samsung', 2200) 
print('\nsearch_by_brand_price')
for p in list1:
    print(p)