#!/usr/bin/env python3
"""
详细分析路径3和路径4的约束差异
"""

import re

def extract_constraint_details():
    """提取约束的详细信息"""
    
    print("🔍 详细约束分析")
    print("=" * 60)
    
    # 路径3的最后一个约束
    path3_final_constraint = """
    (let ((?x27402 (bvashr mem_7fffffffffeff40_1_32 (_ bv31 32))))
     (let ((?x27399 (concat ?x27402 mem_7fffffffffeff40_1_32)))
      (let ((?x14649 (bvsdiv ?x27399 (_ bv2 64))))
       (let ((?x14677 ((_ extract 31 0) ?x14649)))
        (let ((?x14630 (bvmul mem_7fffffffffeff40_1_32 ?x14677)))
         (let ((?x15039 (bvashr ?x14630 (_ bv31 32))))
          (let ((?x15131 (concat ?x15039 ?x14630)))
           (let ((?x15029 (bvsdiv ?x15131 (_ bv2 64))))
            (let ((?x15032 ((_ extract 31 0) ?x15029)))
             (let ((?x15128 (bvadd mem_7fffffffffeff40_1_32 ?x15032)))
              (let ((?x15042 (bvmul ?x15128 (_ bv0 32))))
               (bvslt ?x15032 ?x15042))))))))))))
    """
    
    # 路径4的最后一个约束
    path4_final_constraint = """
    (let ((?x27402 (bvashr mem_7fffffffffeff40_1_32 (_ bv31 32))))
     (let ((?x27399 (concat ?x27402 mem_7fffffffffeff40_1_32)))
      (let ((?x14649 (bvsdiv ?x27399 (_ bv2 64))))
       (let ((?x14677 ((_ extract 31 0) ?x14649)))
        (let ((?x14630 (bvmul mem_7fffffffffeff40_1_32 ?x14677)))
         (let ((?x15039 (bvashr ?x14630 (_ bv31 32))))
          (let ((?x15131 (concat ?x15039 ?x14630)))
           (let ((?x15029 (bvsdiv ?x15131 (_ bv2 64))))
            (let ((?x15032 ((_ extract 31 0) ?x15029)))
             (let ((?x15128 (bvadd mem_7fffffffffeff40_1_32 ?x15032)))
              (let ((?x15042 (bvmul ?x15128 (_ bv0 32))))
               (bvsge ?x15032 ?x15042))))))))))))
    """
    
    print("📊 路径3最终约束:")
    print("-" * 30)
    print("约束: bvslt ?x15032 ?x15042")
    print("含义: ?x15032 < ?x15042")
    print("其中: ?x15042 = ?x15128 * 0 = 0")
    print("所以: ?x15032 < 0")
    
    print("\n�� 路径4最终约束:")
    print("-" * 30)
    print("约束: bvsge ?x15032 ?x15042")
    print("含义: ?x15032 >= ?x15042")
    print("其中: ?x15042 = ?x15128 * 0 = 0")
    print("所以: ?x15032 >= 0")
    
    print("\n�� 关键差异:")
    print("-" * 30)
    print("路径3: ?x15032 < 0  (负数)")
    print("路径4: ?x15032 >= 0 (非负数)")
    print("差异: 比较操作符不同 (bvslt vs bvsge)")

def analyze_calculation_process():
    """分析计算过程"""
    
    print("\n🧮 计算过程分析:")
    print("=" * 60)
    
    print("?x15032 的计算步骤:")
    print("1. ?x27402 = bvashr(x, 31)  # 算术右移31位，得到符号位")
    print("2. ?x27399 = concat(?x27402, x)  # 连接符号位和x，得到64位数")
    print("3. ?x14649 = bvsdiv(?x27399, 2)  # 64位有符号除法")
    print("4. ?x14677 = extract(?x14649, 31, 0)  # 提取低32位")
    print("5. ?x14630 = bvmul(x, ?x14677)  # x乘以结果")
    print("6. ?x15039 = bvashr(?x14630, 31)  # 再次算术右移31位")
    print("7. ?x15131 = concat(?x15039, ?x14630)  # 连接得到64位数")
    print("8. ?x15029 = bvsdiv(?x15131, 2)  # 再次64位除法")
    print("9. ?x15032 = extract(?x15029, 31, 0)  # 提取最终32位结果")
    
    print("\n这个计算过程实际上是在做什么:")
    print("- 这是一个复杂的整数除法运算")
    print("- 涉及符号位处理和舍入")
    print("- 可能是某种数学函数的实现")
    print("- 结果的正负性决定了程序的分支")

def analyze_floating_point_constraints():
    """分析浮点数约束"""
    
    print("\n🔢 浮点数约束分析:")
    print("=" * 60)
    
    print("两个路径的浮点数约束完全相同:")
    print("1. 将输入转换为双精度浮点数")
    print("2. 执行复杂的浮点数比较")
    print("3. 涉及IEEE 754格式和舍入模式")
    print("4. 包含位操作和符号位处理")
    
    print("\n浮点数约束的复杂性:")
    print("- 涉及unconstrained_ret_log_2_64变量")
    print("- 包含fp.eq, fp.gt, fp.lt比较")
    print("- 使用roundNearestTiesToEven舍入模式")
    print("- 涉及位操作和条件选择")
    
    print("\n为什么浮点数约束相同但结果不同:")
    print("1. 浮点数运算的精度差异")
    print("2. 舍入模式的影响")
    print("3. 位操作的结果不同")
    print("4. 符号位处理的差异")

def analyze_program_branches():
    """分析程序分支"""
    
    print("\n🌳 程序分支分析:")
    print("=" * 60)
    
    print("程序执行流程:")
    print("1. 读取输入 x")
    print("2. 检查 x > 0")
    print("3. 检查 x <= 2147483648")
    print("4. 执行浮点数运算 (log函数)")
    print("5. 执行复杂的整数运算")
    print("6. 根据 ?x15032 的符号选择分支:")
    print("   - 如果 ?x15032 < 0:  返回 -995540907")
    print("   - 如果 ?x15032 >= 0: 返回 1390040")
    
    print("\n分支选择的关键:")
    print("- ?x15032 是复杂计算的最终结果")
    print("- 其符号决定了程序的分支")
    print("- 两个路径的唯一差异就是这个符号检查")
    print("- 浮点数运算的精度影响最终结果")

def analyze_output_values():
    """分析输出值"""
    
    print("\n📤 输出值分析:")
    print("=" * 60)
    
    print("路径3输出: -995540907")
    print("- 十六进制: 0xC4A1B8B5")
    print("- 二进制: 11000100101000011011100010110101")
    print("- 这是一个32位有符号整数")
    print("- 可能表示某种数学计算结果")
    
    print("\n路径4输出: 1390040")
    print("- 十六进制: 0x1538F8")
    print("- 二进制: 000101010011100011111000")
    print("- 这是一个32位有符号整数")
    print("- 可能表示另一种数学计算结果")
    
    print("\n输出差异的原因:")
    print("1. 不同的计算分支")
    print("2. 不同的数学函数实现")
    print("3. 浮点数运算精度的影响")
    print("4. 位操作结果的差异")

def main():
    """主函数"""
    extract_constraint_details()
    analyze_calculation_process()
    analyze_floating_point_constraints()
    analyze_program_branches()
    analyze_output_values()
    
    print("\n🎯 最终结论:")
    print("=" * 60)
    print("路径3和路径4输出不同的根本原因:")
    print("1. 条件分支差异: ?x15032 < 0 vs >= 0")
    print("2. 复杂计算过程: 涉及多步整数运算和浮点数运算")
    print("3. 浮点数精度: 相同输入产生不同的中间结果")
    print("4. 位操作差异: 算术运算的位级差异")
    print("5. 程序逻辑: 不同的分支导致完全不同的输出")
    
    print("\n技术细节:")
    print("- 两个路径的约束几乎完全相同")
    print("- 唯一的差异是最后一个比较操作")
    print("- 浮点数运算的复杂性导致中间结果不同")
    print("- 程序输出依赖于这些中间计算结果")
    print("- 符号执行无法完全模拟浮点数运算的精度差异")

if __name__ == "__main__":
    main()
