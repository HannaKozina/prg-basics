def time_string(hours, minutes, time_format):
     if hours < 10 and  minutes < 10 and str(time_format) == '24':
             final_time = '0' + str(hours) + ':' + '0' + str(minutes)
     elif hours < 10 and str(time_format) == '24':
        final_time = '0' + str(hours) + ':' + str(minutes)
     elif minutes < 10 and str(time_format) == '24':
         final_time = str(hours) + ':' + '0' + str(minutes)
   
     elif str(time_format) == '24':
        final_time = str(hours) + ':' + str(minutes)
     return final_time


print(time_string(18, 3, '24'))