
CREATE DATABASE mr_doctor;
USE mr_doctor;
CREATE TABLE medicines (
 id INT AUTO_INCREMENT PRIMARY KEY,
 name VARCHAR(100),
 description TEXT
);
INSERT INTO medicines(name,description) VALUES
('paracetamol','Used for fever and pain'),
('ibuprofen','Used for inflammation and pain');
