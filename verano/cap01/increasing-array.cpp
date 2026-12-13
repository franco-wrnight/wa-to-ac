#include <vector>
#include <iostream>
using namespace std;


int main(){
    int size = 0;
    cin >> size;
    vector<long>bigArray(size);

    for(int i = 0; i < (int)bigArray.size(); i++){
            cin >> bigArray[i];
        }

    return 0;
}
