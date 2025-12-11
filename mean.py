mean1 = 38
wrong_number = 36
correct_number = 56
total_number = 40

sum_wrong = mean1 * total_number
sum_correct = sum_wrong - wrong_number + correct_number
correct_mean = sum_correct / total_number

print("sum of total numbers:" +str(sum_correct))
print("mean of numbers: " + str(correct_mean))
