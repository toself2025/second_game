#include <iostream>
#include <cstdlib>
using namespace std;

int main(int argc, char* argv[]) {
    // 如果 Python 传了两个数字过来
    if (argc == 3) {
        int a = atoi(argv[1]); // 把传进来的字符串变成数字
        int b = atoi(argv[2]);
        cout << a + b << endl; // 输出结果
    } else {
        cout << "请给我两个数字！" << endl;
    }
    return 0;
}
