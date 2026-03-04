def prob_and_b(a, b, total):
    #probability of event a
    prob_a = orange/total
    #probability of event b 
    prob_b = blue/total
    #probability of intersection of events a and b
    prob_AandB = prob_a * prob_b
    # add return statement here 
    return round(prob_AandB,3)
# taking input for total number of orange and blue balls
orange = int(input("enter number of orange balls "))
blue = int(input("enter number of blue balls "))
total = orange+blue
#call function for final result 
print('probability of getting 1st orange and 2nd blue ball: ')
print(prob_and_b(orange, blue, total))