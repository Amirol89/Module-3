gender = input('Enter your gender: ')
hb = float(input('Enter hemoglobin value '))
if gender == "female":
    if hb < 117:
        print ('hemoglobin is low')
    elif 117 <= hb <= 155:
        print('hemoglobin is normal')
    elif hb >155:
        print('hemoglobin is high')
elif gender == "male":
    if hb < 134:
        print('hemoglobin is low')
    elif 134 <= hb <=167:
        print('hemoglobin is normal')
    else:  # hb > 167
        print('hemoglobin is high')