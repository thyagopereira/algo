// Implement an algorithm to determine if a string has all unique char
// What if u cannot use auxiliar data structures ? 


// Case 1 - Utilizando estrutura de dados auxiliar.

#include <iostream>
#include <set>
#include <string>


using namespace std;

bool isUnique(string s) {
    set<char> aux;
    for(char c: s){
        if(aux.count(c)){
            return false;
        }
        else{
            aux.insert(c);
        }
    }
    return true;

}

// Case 2 - Sem utilizar nenhuma estrutura de dados.

// O truque aqui é apelar para a força bruta, sem espaço auxiliar será
// necessário contar ocorrencias.
// Porém caso, permita ordenar, vc pode apelar para ordenação + sliding window.


#include <algorithm>

using namespace std;

bool isUniqueNoAux(string s){
    if(s.length() < 2){
        return false;
    } 

    sort(s.begin(), s.end());
    size_t i = 0; size_t j = i + 1;

    while(j < (s.length() - 1)){
        if(s[i] == s[j]){
            return false;
        }
        
        j++; i++;
    }

    return true;
}


int main() {
    cout << isUnique("abc") << "\n" ; // Expected true
    cout << isUnique("hello") << "\n"; // Expected false

    cout << isUniqueNoAux("abc") << "\n";
    cout << isUniqueNoAux("hello") << "\n";
}