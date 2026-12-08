products = {
  "k500": {
  "brand" : "iphone",
  "price" : "2000",
  "model": "11pro"
  },
  "k280":{
      "brand": "samsung",
      "price": "3000",
      "model": "S24"
  },
  "k700":{
      "brand" : "honor",
      "price": "1500",
      "model": "i5"
  }

 }

products = {}


productKod = input("enteer the product kod:")
brand = input("enteer the product brand :")
price = input("enteer the product price :")
model = input("enteer the product model :")

#products[productKod]:{
#   "brand" : brand,
 ##   "model" : model
#
#}
products.update({
productKod:{
    "brand" : brand,
    "price" : price,
    "model" : model
}
})


productKod = input("enteer the product kod:")
brand = input("enteer the product brand :")
price = input("enteer the product price :")
model = input("enteer the product model :")

products.update({
productKod:{
    "brand" : brand,
    "price" : price,
    "model" : model
}
})


productKod = input("enteer the product kod:")
brand = input("enteer the product brand :")
price = input("enteer the product price :")
model = input("enteer the product model :")

products.update({
productKod:{
    "brand" : brand,
    "price" : price,
    "model" : model
}
})

print(products)


code = input("enter the code of the phone you want")
products[code]
characteristics = products[code]
print(f"the product code you wnt {code}, brand {characteristics['brand']}, price{characteristics['price']},model{characteristics['model']}")
