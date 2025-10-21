let limit = 15;
let i = 1;


while (i <= limit) {
    let div_by_3_check = (i / 3) * 3;
    let div_by_5_check = (i / 5) * 5;

    let is_div_by_3 = 0;
    if (div_by_3_check == i) {
        is_div_by_3 = 1;
    }

    let is_div_by_5 = 0;
    if (div_by_5_check == i) {
        is_div_by_5 = 1;
    }

    if (is_div_by_3 == 1) {
        if (is_div_by_5 == 1) {
            print(35); 
        } else {
            print(3);
        }
    } else {
        if (is_div_by_5 == 1) {
            print(5);
        } else {
            print(i);
        }
    }

    i = i + 1;
}