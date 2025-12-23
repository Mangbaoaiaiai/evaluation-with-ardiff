#!/usr/bin/env python3
"""
验证angr的具体化过程
"""

import angr
import claripy

def verify_concretization():
    print("=== 验证angr具体化过程 ===")
    
    # 加载测试程序
    project = angr.Project('./test_angr_output', auto_load_libs=False)
    
    # 创建scanf hook
    class ScanfHook(angr.SimProcedure):
        def run(self, fmt_ptr, *args):
            # 创建符号变量
            sym_var = claripy.BVS('input_x', 32)
            # 添加约束
            self.state.solver.add(sym_var >= 0)
            self.state.solver.add(sym_var <= 15)
            # 存储到内存
            self.state.memory.store(args[0], sym_var)
            return 1
    
    # Hook scanf
    project.hook_symbol('scanf', ScanfHook())
    
    # 创建初始状态
    state = project.factory.entry_state()
    
    # 创建仿真管理器
    simgr = project.factory.simulation_manager(state)
    
    # 运行符号执行
    simgr.run()
    
    print(f"发现 {len(simgr.deadended)} 个终止状态")
    
    # 分析路径3 (对应Bess/bessi1/Eq的路径2)
    if len(simgr.deadended) >= 3:
        state = simgr.deadended[2]  # 路径3: ax <= 3.75 且 x < 0
        
        print(f"\n--- 分析路径3 (对应Bess路径2) ---")
        
        # 获取输出
        output = state.posix.dumps(1).decode(errors='ignore').strip()
        print(f"程序输出: {output}")
        
        # 获取约束
        constraints = state.solver.constraints
        print(f"约束数量: {len(constraints)}")
        
        # 分析关键约束
        for i, constraint in enumerate(constraints):
            if i >= 10:  # 只看最后两个约束
                print(f"  约束{i+1}: {constraint}")
        
        # 尝试求解多个解
        if state.solver.satisfiable():
            print(f"\n--- 求解多个解 ---")
            input_var = state.solver.BVS('input_x', 32)
            
            # 求解第一个解
            try:
                sol1 = state.solver.eval(input_var, cast_to=int)
                print(f"解1: {sol1}")
                
                # 添加约束排除第一个解
                state.solver.add(input_var != sol1)
                
                # 求解第二个解
                if state.solver.satisfiable():
                    sol2 = state.solver.eval(input_var, cast_to=int)
                    print(f"解2: {sol2}")
                else:
                    print("没有第二个解")
                    
            except Exception as e:
                print(f"求解失败: {e}")
        else:
            print("约束不可满足")

if __name__ == "__main__":
    verify_concretization()
