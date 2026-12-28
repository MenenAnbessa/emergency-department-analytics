SELECT COUNT(*) AS encounters, AVG(waiting_time_minutes) AS average_wait, AVG(length_of_stay_minutes) AS average_los, AVG(prolonged_stay) AS prolonged_rate FROM encounters;
SELECT arrival_hour, COUNT(*) AS encounters, AVG(waiting_time_minutes) AS average_wait FROM encounters GROUP BY arrival_hour ORDER BY arrival_hour;
SELECT triage_acuity, COUNT(*) AS encounters, AVG(waiting_time_minutes) AS average_wait, AVG(length_of_stay_minutes) AS average_los FROM encounters GROUP BY triage_acuity ORDER BY triage_acuity;
SELECT day_of_week, arrival_hour, COUNT(*) AS encounters FROM encounters GROUP BY day_of_week, arrival_hour;
