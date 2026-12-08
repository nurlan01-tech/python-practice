from stegano import lsb

input_image = "zombi.png"
output_image = "zombi_encoded.png"

message = "Nurlan - Level 1 CryptoZombie completed"

lsb.hide(input_image, message).save(output_image)

print("Mesaj gizlədildi və yadda saxlanıldı: ", output_image)
