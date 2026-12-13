use std::collections::{HashMap, HashSet};
use std::io::Read;

#[derive(Debug)]
enum Button {
    Append(i32),
    Multiply(i32),
    Division(i32),
    Replace(i32, i32),
    Octal,
    BackSpace,
}

impl Button {
    fn from_str(text: &str) -> Button {
        let text = &text[1..text.len() - 1];
        match text {
            "oct" => Button::Octal,
            "bksp" => Button::BackSpace,
            _ => {
                let text: Vec<char> = text.chars().collect();
                if text.len() == 1 {
                    Button::Append(text[0] as i32 - '0' as i32)
                } else if text[0] == '*' {
                    Button::Multiply(text[1] as i32 - '0' as i32)
                } else if text[0] == '/' {
                    Button::Division(text[1] as i32 - '0' as i32)
                } else {
                    let v1 = text[0] as i32 - '0' as i32;
                    let v2 = text[text.len() - 1] as i32 - '0' as i32;
                    Button::Replace(v1, v2)
                }
            }
        }
    }

    fn to_str(&self) -> String {
        let s = match self {
            Button::Append(v) => v.to_string(),
            Button::Multiply(v) => format!("*{}", *v),
            Button::Division(v) => format!("/{}", *v),
            Button::Replace(v1, v2) => format!("{}->{}", *v1, *v2),
            Button::Octal => "oct".to_string(),
            Button::BackSpace => "bksp".to_string(),
        };

        format!("[{}]", s)
    }

    fn apply(&self, x: i32) -> i32 {
        match self {
            Button::Append(v) => x * 10 + v,
            Button::Multiply(v) => x * v,
            Button::Division(v) => x / v,
            Button::Replace(v1, v2) => {
                let mut x1 = x;
                let mut x2 = 0;
                let mut factor = 1;

                while x1 >= 0 {
                    let v = x1 % 10;
                    x2 += factor * if v == *v1 { *v2 } else { v };

                    factor *= 10;
                    x1 /= 10;

                    if x1 == 0 {
                        break;
                    }
                }

                x2
            }
            Button::Octal => {
                let mut x1 = x;
                let mut x2 = 0;
                let mut factor = 1;

                while x1 > 0 {
                    let v = x1 % 8;
                    x2 += factor * v;

                    factor *= 10;
                    x1 /= 8;
                }

                x2
            }
            Button::BackSpace => x / 10,
        }
    }
}

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    std::io::stdin().read_to_string(&mut buf)?;

    let buttons: Vec<Button> = buf
        .trim()
        .split_ascii_whitespace()
        .map(|s| Button::from_str(s))
        .collect();

    println!("{}", solve(buttons));

    Ok(())
}

fn solve(buttons: Vec<Button>) -> i32 {
    let mut final_values = HashMap::new();
    final_values.insert(0, vec![]);

    f(&mut vec![], 0, &buttons, &mut final_values);
    let ans = final_values.keys().sum();

    let mut final_values = final_values.iter().map(|v| (v.0, v.1)).collect::<Vec<_>>();
    final_values.sort();
    for (v0, v1) in final_values {
        println!("{}: {}", v0, v1.join(", "));
    }

    ans
}

fn f(
    indexes: &mut Vec<usize>,
    value: i32,
    buttons: &Vec<Button>,
    final_values: &mut HashMap<i32, Vec<String>>,
) {
    if indexes.len() >= 3 {
        return;
    }

    for index in 0..buttons.len() {
        indexes.push(index);
        let new_value = buttons[index].apply(value);

        let s: String = indexes.iter().map(|i| buttons[*i].to_str()).collect();
        if final_values.contains_key(&new_value) {
            final_values.get_mut(&new_value).unwrap().push(s);
        } else {
            final_values.insert(new_value, vec![s]);
        }

        f(indexes, new_value, buttons, final_values);
        indexes.pop();
    }
}
