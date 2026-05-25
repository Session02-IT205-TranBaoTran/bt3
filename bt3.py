print('---ENTER NEW INFORMATION FOR NEW PATIENT---');
patient_name = input('Họ và tên bệnh nhân: ');
patient_age = int(input('Tuổi bệnh nhân: '));

if patient_name == "" or patient_name.isspace() or patient_age < 0 or patient_age > 150:
    print('LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!')
else:

    if patient_age < 6:
        result = 'PRIORITY: Pediatric patients - Refer directly to the Pediatric Clinic.';
    elif patient_age >= 80:
        result = 'PRIORITY: Elderly patients - Wheelchair assistance, transfer to Geriatric clinic.';
    else:
        result = 'ROUTE EXAMINATION: Please take a number and wait for your turn in the lobby.';

    print('---Comprehensive electronic medical examination form---');
    print('Tên bệnh nhân:',patient_name);
    print('Tuổi:',patient_age);
    print('Kết quả phân luồng:', result);