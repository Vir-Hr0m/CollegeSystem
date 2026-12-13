#include <iostream>
#include <string>
#include <vector>
#include <fstream>
#include <sstream>

using namespace std;

struct Student {
  int stu_ID;
  string stu_FIO;
  int stu_AGE;
};

struct Grade {
int gra_Bal;
int gra_ID;
};

void saveStudents(const vector<Student>& students) {
ofstream file("data/students.csv");
  if (!file.is_open()) {
    cerr << "Не удалось открыть файл" << endl;
    return;
  }
  for (const Student& s : students) {
    file << s.stu_ID << "," << s.stu_FIO << "," << s.stu_AGE << endl;
  }
}

vector<Student> loadStudents() {
  vector<Student> students;
  ifstream file("data/students.csv");
  if (!file.is_open()) {
    cerr << "Не удалось открыть файл" << endl;
    return students;
  }

  string line;
  while (getline(file, line)) {
    stringstream ss(line);
    string id, fio, age;
    getline(ss, id, ',');
    getline(ss, fio, ',');
    getline(ss, age, ',');
    students.push_back({stoi(id), fio, stoi(age)});
  }
  return students;
}

void saveGrades(const vector<Grade>& grades) {
ofstream file("data/grades.csv");
  if (!file.is_open()) {
    cerr << "Не удалось открыть файл" << endl;
    return;
  }
  for (const Grade& g : grades) {
    file << g.gra_ID << "," << g.gra_Bal << endl;
  }
}

vector<Grade> loadGrades() {
  vector<Grade> grades;
  ifstream file("data/grades.csv");
  if (!file.is_open()) {
    cerr << "Не удалось открыть файл" << endl;
    return grades;
  }

  string line;
  while (getline(file, line)) {
    stringstream ss(line);
    string id, bal;
    getline(ss, id, ',');
    getline(ss, bal, ',');
    grades.push_back({stoi(bal), stoi(id)});
  }
  return grades;
}

void findById(const vector<Student>& students, int id) {
  for (const Student& s : students) {
  if (id == s.stu_ID){
    cout << s.stu_ID << "," << s.stu_FIO << "," << s.stu_AGE << endl;
  return;
  }
  }
  cerr << "Не удалось найти студента" << endl;
}

int main(int argc, char* argv[]) {
  if (argc < 2){
    cerr << "Нет команды" << endl;
    return 1;
  }
  string command = argv[1];

  if (command == "load_students") {
    vector<Student> students = loadStudents();
    for (const Student& s : students) {
      cout << s.stu_ID << "," << s.stu_FIO << "," << s.stu_AGE << endl;
    }
  }
    else if (command == "find") {
      if (argc < 3){
        cerr << "Нет ID" << endl;
        return 1;
      }   

      int id = stoi(argv[2]);
      vector<Student> students = loadStudents();
      findById(students, id);
    }
    else if (command == "save_students") {
      vector<Student> students;
      string line;
      while(getline(cin, line)) {
        stringstream ss(line);
    string id, fio, age;
    getline(ss, id, ',');
    getline(ss, fio, ',');
    getline(ss, age, ',');
    students.push_back({stoi(id), fio, stoi(age)});
      }
      saveStudents(students);
    }
    else if (command == "load_grades") {
      vector<Grade> grades = loadGrades();
      for (const Grade& g : grades) {
        cout << g.gra_ID << "," << g.gra_Bal << endl;
      }
    }
    else if (command == "save_grades") {
      vector<Grade> grades;
      string line;
      while(getline(cin, line)) {
        stringstream ss(line);
    string id, bal;
    getline(ss, id, ',');
    getline(ss, bal, ',');
    grades.push_back({stoi(bal), stoi(id)});
      }
      saveGrades(grades);
    }
    else {
      cerr << "Неизвестная команда" << endl;
      return 1;
    }
    return 0;
  }
