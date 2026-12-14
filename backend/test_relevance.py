
from app.services.relevance import calculate_similarity

post = "Swiggy is offering Diwali discounts and cashback on food orders through digital payments."

phonepe_interests = "Digital payments, UPI cashback offers, payment partnerships and financial technology."

bajaj_interests = "Automobile manufacturing, electric vehicles, motorcycles and vehicle engineering."

phonepe_score = calculate_similarity(post, phonepe_interests)
bajaj_score = calculate_similarity(post, bajaj_interests)

print("PhonePe relevance:", phonepe_score)
print("Bajaj Auto relevance:", bajaj_score)

