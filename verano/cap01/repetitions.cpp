#include <iostream>
#include <vector>
#include <string>

using namespace std;

int printMax(vector<int> freq){
    int max = 0;
    for(int i = 0; i < (int)freq.size(); i++){
        if(freq[i] > max)
        max = freq[i];
    }

    return max;
}
int main(){
    string chain;
    cin >> chain;

    vector<char> letters;
    vector<int> freq;

    for(int i = 0; i < (int)chain.size(); i++) {
        if(i == 0 || chain[i] != chain[i - 1]){
            letters.push_back(chain[i]);
            freq.push_back(1);
        } else {
            freq.back()++;
        }
    }

    cout << printMax(freq) << endl;


    return 0;
}