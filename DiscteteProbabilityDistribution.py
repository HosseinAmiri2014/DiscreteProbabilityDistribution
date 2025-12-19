#1. Question one

from scipy.stats import binom

# تعداد پرتاب‌ها
n = 11

# احتمال آمدن شیر در هر پرتاب (سکه سالم)
p = 0.5

# محاسبه احتمال برنده شدن: حداقل 7 بار شیر
# P(X >= 7)
prob_win = 1 - binom.cdf(6, n, p)

print(f"{prob_win: .5f}")
print(100*"#")

#***********************************************************************

#2. Question two


from scipy.stats import binom

# تعداد افراد بیمه‌شده
n = 5

# احتمال زنده ماندن هر فرد پس از 30 سال
p = 2 / 3

# الف) احتمال اینکه هر پنج نفر پس از 30 سال زنده باشند
# P(X = 5)
prob_all_alive = binom.pmf(5, n, p)

# ب) احتمال اینکه حداقل سه نفر زنده باشند
# P(X ≥ 3) = 1 - P(X ≤ 2)
prob_at_least_three = binom.sf(2, n, p)

# ج) احتمال اینکه دقیقاً دو نفر زنده باشند
# P(X = 2)
prob_exactly_two = binom.pmf(2, n, p)

print(f"{prob_all_alive:.6f}")
print(f"{prob_at_least_three:.6f}")
print(f"{prob_exactly_two:.6f}")


#or

import numpy as np
from scipy.stats import poisson

# تعداد افراد
n = 5

# احتمال زنده ماندن هر فرد
p = 2 / 3

# پارامتر توزیع پواسون (λ = n × p)
lam = n * p

# الف) احتمال اینکه هر پنج نفر زنده باشند (X = 5)
prob_all_alive = poisson.pmf(5, lam)

# ب) احتمال اینکه حداقل سه نفر زنده باشند (X ≥ 3)
# P(X ≥ 3) = 1 - P(X ≤ 2)
prob_at_least_three = 1 - poisson.cdf(2, lam)

# ج) احتمال اینکه دقیقاً دو نفر زنده باشند (X = 2)
prob_exactly_two = poisson.pmf(2, lam)

print(f"{prob_all_alive:.5f}")
print(f"{prob_at_least_three:.5f}")
print(f"{prob_exactly_two:.5f}")
print(100*"#")


#***********************************************************************

#3. Question three

import numpy as np
from scipy.stats import geom

# احتمال معیوب بودن هر لامپ
p_defective = 5 / 75  # = 1/15

# محاسبه احتمال اینکه اولین لامپ معیوب در آزمایش ششم پیدا شود
k = 6  # شماره آزمایش
probability = geom.pmf(k, p_defective)

print(f"{probability:.4f}")
print(100*"#")

#***********************************************************************

#4. Question four

from scipy.stats import poisson

# میانگین خرابی در هر 4 ماه
lam = 1  # چون به طور متوسط هر 4 ماه یک‌بار خراب می‌شود

# الف) احتمال خراب نشدن در مدت 4 ماه
p_a = poisson.pmf(0, lam)

# ب) احتمال یک بار خراب شدن در مدت 4 ماه
p_b = poisson.pmf(1, lam)

# ج) احتمال دو بار خراب شدن در مدت 4 ماه
p_c = poisson.pmf(2, lam)

# د) احتمال سه بار خراب شدن در مدت 4 ماه
p_d = poisson.pmf(3, lam)

print(p_a, p_b, p_c, p_d)
