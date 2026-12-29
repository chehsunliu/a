use std::collections::VecDeque;

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let instructions = read_input_data()?;

    let mut acc = 2026;
    for instruction in instructions {
        let new_acc = match instruction.instruction_type {
            InstructionType::Plus => instruction.x + acc,
            InstructionType::Minus => instruction.x - acc,
        };
        acc = match instruction.condition {
            Some(Condition::LessThan(other)) => {
                if acc < other {
                    new_acc
                } else {
                    acc
                }
            }
            Some(Condition::GreaterThan(other)) => {
                if acc > other {
                    new_acc
                } else {
                    acc
                }
            }
            None => new_acc,
        };
        println!("> {} ({:?})", acc, instruction);
    }

    println!("{}", acc);

    Ok(())
}

#[derive(Debug)]
struct Instruction {
    x: i128,
    instruction_type: InstructionType,
    condition: Option<Condition>,
}

#[derive(Debug)]
enum InstructionType {
    Plus,
    Minus,
}

#[derive(Debug)]
enum Condition {
    LessThan(i128),
    GreaterThan(i128),
}

fn read_input_data() -> std::io::Result<Vec<Instruction>> {
    let mut buf = String::new();
    let mut instructions: Vec<Instruction> = vec![];

    while std::io::stdin().read_line(&mut buf)? > 0 {
        let (_, s) = buf.trim().split_once(" = ").unwrap();
        let tokens = s.split(" ").collect::<Vec<&str>>();

        let mut instruction = if tokens[0] == "acc" {
            Instruction {
                x: tokens[2].parse().unwrap(),
                instruction_type: InstructionType::Plus,
                condition: None,
            }
        } else {
            Instruction {
                x: tokens[0].parse().unwrap(),
                instruction_type: InstructionType::Minus,
                condition: None,
            }
        };

        if tokens.len() == 7 {
            let v = tokens[6].parse().unwrap();
            match tokens[5] {
                "<" => instruction.condition = Some(Condition::LessThan(v)),
                ">" => instruction.condition = Some(Condition::GreaterThan(v)),
                _ => unreachable!(),
            }
        }

        instructions.push(instruction);
        buf.clear();
    }

    Ok(instructions)
}
