import matplotlib.pyplot as plt

ages = [22, 25, 30, 35, 40, 22, 28, 30, 35, 42, 25, 26, 33, 38, 29, 31, 34, 36, 37, 40]
genders = ['Male', 'Female', 'Male', 'Male', 'Female', 'Female', 'Male', 'Female', 'Male', 'Female',
           'Male', 'Female', 'Male', 'Female', 'Male', 'Female', 'Male', 'Male', 'Female', 'Male']

gender_counts = {'Male': genders.count('Male'), 'Female': genders.count('Female')}

plt.figure(figsize=(6, 4))
plt.bar(gender_counts.keys(), gender_counts.values(), color=['skyblue', 'lightpink'])
plt.title('Gender Distribution')
plt.xlabel('Gender')
plt.ylabel('Count')
plt.show()
plt.figure(figsize=(6, 4))
plt.hist(ages, bins=5, color='lightgreen', edgecolor='black')
plt.title('Age Distribution')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.show()
