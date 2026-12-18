use std::cmp::max;
use std::collections::{HashMap, HashSet, VecDeque};

#[derive(Debug)]
enum LocationInstruction {
    Absolute {
        left: String,
        x: i32,
        y: i32,
    },
    Relative {
        left: String,
        right: String,
        x_offset: i32,
        y_offset: i32,
    },
    Between {
        left: String,
        right1: String,
        right2: String,
    },
}

impl LocationInstruction {
    fn from_str(line: &str) -> LocationInstruction {
        if line.contains("is at") {
            let (token1, token2) = line.split_once(" is at ").unwrap();
            let (x, y) = token2.split_once(',').unwrap();
            LocationInstruction::Absolute {
                left: token1.to_string(),
                x: x.parse().unwrap(),
                y: y.parse().unwrap(),
            }
        } else if line.contains("is between") {
            let (token1, token2) = line.split_once(" is between ").unwrap();
            let (r1, r2) = token2.split_once(" and ").unwrap();
            LocationInstruction::Between {
                left: token1.to_string(),
                right1: r1.to_string(),
                right2: r2.to_string(),
            }
        } else {
            let (token1, token2) = line.split_once(" is ").unwrap();
            let (token2, token3) = token2.split_once(" from ").unwrap();
            let (x, y) = token2.split_once(',').unwrap();
            LocationInstruction::Relative {
                left: token1.to_string(),
                right: token3.to_string(),
                x_offset: x.parse().unwrap(),
                y_offset: y.parse().unwrap(),
            }
        }
    }

    fn left(&self) -> &str {
        match self {
            LocationInstruction::Absolute { left, .. } => left,
            LocationInstruction::Relative { left, .. } => left,
            LocationInstruction::Between { left, .. } => left,
        }
    }
}

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();
    let mut instructions: HashMap<String, LocationInstruction> = HashMap::new();

    while std::io::stdin().read_line(&mut buf)? > 0 {
        let instruction = LocationInstruction::from_str(buf.trim());
        instructions.insert(instruction.left().to_string(), instruction);
        buf.clear();
    }

    println!("{}", solve(instructions));

    Ok(())
}

fn solve(instructions: HashMap<String, LocationInstruction>) -> String {
    let (x, y) = f("SHOVEL", &instructions);
    format!("{},{}", x, y)
}

fn f(target: &str, instructions: &HashMap<String, LocationInstruction>) -> (i32, i32) {
    match instructions.get(target).unwrap() {
        LocationInstruction::Absolute { left: _, x, y } => (*x, *y),
        LocationInstruction::Relative {
            left: _,
            right,
            x_offset,
            y_offset,
        } => {
            let (x, y) = f(right, instructions);
            (x + x_offset, y + y_offset)
        }
        LocationInstruction::Between {
            left: _,
            right1,
            right2,
        } => {
            let (x1, y1) = f(right1, instructions);
            let (x2, y2) = f(right2, instructions);
            ((x1 + x2) / 2, (y1 + y2) / 2)
        }
    }
}
