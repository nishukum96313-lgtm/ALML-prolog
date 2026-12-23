disease = 0.01
positive = 0.90
false_positive = 0.05

p = (disease * positive) / (
    disease * positive + (1 - disease) * false_positive
)

print("Posterior Probability:", round(p, 4))
