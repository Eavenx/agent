import pandas as pd
import numpy as np
from datetime import datetime
from typing import Dict, List, Tuple
import warnings
warnings.filterwarnings('ignore')

class CustomerOperationReportGenerator:
    """
    自动化客群运营分析报告生成系统
    支持多维度分析和智能洞察结论生成
    """
    
    def __init__(self, data: pd.DataFrame, branch_name: str = '全行'):
        self.data = data
        self.branch_name = branch_name
        self.config = self._init_config()
        self.insights = {}
        self.conclusions = []
        
    def _init_config(self) -> Dict:
        """初始化分析配置和阈值"""
        return {
            'health_score_threshold': 60,
            'high_risk_threshold': 30,
            'efficiency_benchmark': 85,
            'growth_target': 15,
            'execution_rate_target': 90,
            'period_comparison_months': 1,
        }
    
    def generate_report(self) -> Dict:
        """生成完整的分析报告"""
        print(f"正在生成 {self.branch_name} 的运营分析报告...")
        
        # 1. 客群健康度分析
        health_analysis = self._analyze_customer_health()
        
        # 2. 经营效能分析
        efficiency_analysis = self._analyze_operational_efficiency()
        
        # 3. 增长潜力分析
        growth_analysis = self._analyze_growth_potential()
        
        # 4. 队伍执行力分析
        execution_analysis = self._analyze_team_execution()
        
        # 5. 时间趋势分析
        trend_analysis = self._analyze_time_trend()
        
        # 6. 同期对比分析
        period_comparison = self._analyze_period_comparison()
        
        # 7. 归因分析
        attribution_analysis = self._analyze_attribution()
        
        # 8. 生成重点洞察结论
        conclusions = self._generate_key_insights(
            health_analysis, efficiency_analysis, growth_analysis,
            execution_analysis, trend_analysis, period_comparison, attribution_analysis
        )
        
        report = {
            'report_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'branch': self.branch_name,
            'customer_health': health_analysis,
            'operational_efficiency': efficiency_analysis,
            'growth_potential': growth_analysis,
            'team_execution': execution_analysis,
            'time_trend': trend_analysis,
            'period_comparison': period_comparison,
            'attribution_analysis': attribution_analysis,
            'key_conclusions': conclusions,
        }
        
        return report
    
    def _analyze_customer_health(self) -> Dict:
        """
        客群健康度分析
        维度：价值提升率、流失率趋势、临界客户提升率、财私客户渗透率、纯活期客群风险度
        """
        analysis = {}
        
        if '价值提升率' in self.data.columns:
            analysis['value_growth_rate'] = {
                'value': self.data['价值提升率'].mean(),
                'status': '优秀' if self.data['价值提升率'].mean() > 10 else '需改进',
                'description': f"本期价值客户提升率为 {self.data['价值提升率'].mean():.2f}%"
            }
        
        if '流失率' in self.data.columns:
            analysis['churn_rate'] = {
                'value': self.data['流失率'].mean(),
                'status': '良好' if self.data['流失率'].mean() < 5 else '预警',
                'description': f"客户流失率为 {self.data['流失率'].mean():.2f}%"
            }
        
        if '临界客户提升率' in self.data.columns:
            analysis['critical_customer_improvement'] = {
                'value': self.data['临界客户提升率'].mean(),
                'status': '优秀' if self.data['临界客户提升率'].mean() > 20 else '一般',
                'description': f"临界客户提升率为 {self.data['临界客户提升率'].mean():.2f}%"
            }
        
        if '财私客户渗透率' in self.data.columns:
            analysis['wealth_customer_penetration'] = {
                'value': self.data['财私客户渗透率'].mean(),
                'status': '高' if self.data['财私客户渗透率'].mean() > 30 else '中',
                'description': f"财私客户渗透率为 {self.data['财私客户渗透率'].mean():.2f}%"
            }
        
        if '纯活期风险度' in self.data.columns:
            risk_level = self.data['纯活期风险度'].mean()
            analysis['current_account_risk'] = {
                'value': risk_level,
                'status': '高风险' if risk_level > 70 else ('中风险' if risk_level > 40 else '低风险'),
                'description': f"纯活期客群风险度为 {risk_level:.2f}%"
            }
        
        return analysis
    
    def _analyze_operational_efficiency(self) -> Dict:
        """
        经营效能分析
        维度：同组机构间差异分析、网点效能、人均效能
        """
        analysis = {}
        
        if '网点效能' in self.data.columns:
            branch_efficiency = self.data.groupby('支行')['网点效能'].mean()
            analysis['branch_efficiency'] = {
                'mean': branch_efficiency.mean(),
                'std': branch_efficiency.std(),
                'max_branch': branch_efficiency.idxmax(),
                'max_value': branch_efficiency.max(),
                'min_branch': branch_efficiency.idxmin(),
                'min_value': branch_efficiency.min(),
                'description': f"网点效能均值 {branch_efficiency.mean():.2f}，差异系数 {(branch_efficiency.std()/branch_efficiency.mean()):.2%}"
            }
        
        if '人均效能' in self.data.columns:
            analysis['per_capita_efficiency'] = {
                'value': self.data['人均效能'].mean(),
                'status': '优秀' if self.data['人均效能'].mean() > self.config['efficiency_benchmark'] else '需改进',
                'description': f"人均效能为 {self.data['人均效能'].mean():.2f}"
            }
        
        # 同组机构间差异分析
        if '支行' in self.data.columns and '经营效能得分' in self.data.columns:
            branch_scores = self.data.groupby('支行')['经营效能得分'].mean().sort_values(ascending=False)
            analysis['branch_comparison'] = {
                'top_3_branches': branch_scores.head(3).to_dict(),
                'bottom_3_branches': branch_scores.tail(3).to_dict(),
                'variance_ratio': f"{(branch_scores.std()/branch_scores.mean()):.2%}"
            }
        
        return analysis
    
    def _analyze_growth_potential(self) -> Dict:
        """
        增长潜力分析
        维度：新资金流入率、新客增长率、活动转化和留存
        """
        analysis = {}
        
        if '新资金流入率' in self.data.columns:
            analysis['new_fund_inflow'] = {
                'value': self.data['新资金流入率'].mean(),
                'status': '强势' if self.data['新资金流入率'].mean() > 20 else '正常',
                'description': f"新资金流入率为 {self.data['新资金流入率'].mean():.2f}%"
            }
        
        if '新客增长率' in self.data.columns:
            analysis['new_customer_growth'] = {
                'value': self.data['新客增长率'].mean(),
                'target': self.config['growth_target'],
                'achievement_rate': f"{(self.data['新客增长率'].mean()/self.config['growth_target']*100):.1f}%",
                'description': f"新客增长率为 {self.data['新客增长率'].mean():.2f}%，目标为 {self.config['growth_target']}%"
            }
        
        if '活动转化率' in self.data.columns:
            analysis['activity_conversion'] = {
                'value': self.data['活动转化率'].mean(),
                'description': f"活动转化率为 {self.data['活动转化率'].mean():.2f}%"
            }
        
        if '留存率' in self.data.columns:
            analysis['retention_rate'] = {
                'value': self.data['留存率'].mean(),
                'status': '优秀' if self.data['留存率'].mean() > 85 else '良好',
                'description': f"客户留存率为 {self.data['留存率'].mean():.2f}%"
            }
        
        return analysis
    
    def _analyze_team_execution(self) -> Dict:
        """
        队伍执行力分析
        维度：面访完成率、柜面开卡率、联络触达率
        """
        analysis = {}
        
        if '面访完成率' in self.data.columns:
            visit_rate = self.data['面访完成率'].mean()
            analysis['visit_completion'] = {
                'value': visit_rate,
                'target': self.config['execution_rate_target'],
                'status': '达标' if visit_rate >= self.config['execution_rate_target'] else '未达标',
                'gap': visit_rate - self.config['execution_rate_target'],
                'description': f"面访完成率为 {visit_rate:.2f}%，目标为 {self.config['execution_rate_target']}%"
            }
        
        if '柜面开卡率' in self.data.columns:
            card_rate = self.data['柜面开卡率'].mean()
            analysis['counter_card_opening'] = {
                'value': card_rate,
                'status': '优秀' if card_rate > 70 else '良好',
                'description': f"柜面开卡率为 {card_rate:.2f}%"
            }
        
        if '联络触达率' in self.data.columns:
            contact_rate = self.data['联络触达率'].mean()
            analysis['contact_reach'] = {
                'value': contact_rate,
                'status': '达标' if contact_rate >= 85 else '需改进',
                'description': f"联络触达率为 {contact_rate:.2f}%"
            }
        
        return analysis
    
    def _analyze_time_trend(self) -> Dict:
        """时间维度趋势分析"""
        analysis = {}
        
        if '日期' in self.data.columns or '月份' in self.data.columns:
            time_col = '月份' if '月份' in self.data.columns else '日期'
            
            # 关键指标的时间趋势
            key_metrics = ['价值提升率', '流失率', '新客增长率', '面访完成率']
            for metric in key_metrics:
                if metric in self.data.columns:
                    trend = self.data.groupby(time_col)[metric].mean()
                    trend_direction = '上升' if trend.iloc[-1] > trend.iloc[0] else '下降'
                    change_rate = ((trend.iloc[-1] - trend.iloc[0]) / trend.iloc[0] * 100) if trend.iloc[0] != 0 else 0
                    
                    analysis[metric] = {
                        'current_value': trend.iloc[-1],
                        'previous_value': trend.iloc[0],
                        'direction': trend_direction,
                        'change_rate': f"{change_rate:.2f}%%",
                        'description': f"{metric} 呈现{trend_direction}趋势，环比{abs(change_rate):.2f}%"
                    }
        
        return analysis
    
    def _analyze_period_comparison(self) -> Dict:
        """同期对比分析"""
        analysis = {}
        
        if '日期' in self.data.columns:
            try:
                self.data['日期'] = pd.to_datetime(self.data['日期'])
                current_month = self.data['日期'].max()
                previous_month = current_month - pd.DateOffset(months=self.config['period_comparison_months'])
                
                current_data = self.data[self.data['日期'].dt.to_period('M') == current_month.to_period('M')]
                previous_data = self.data[self.data['日期'].dt.to_period('M') == previous_month.to_period('M')]
                
                metrics = ['价值提升率', '流失率', '新客增长率', '面访完成率']
                for metric in metrics:
                    if metric in self.data.columns:
                        current_val = current_data[metric].mean() if len(current_data) > 0 else 0
                        previous_val = previous_data[metric].mean() if len(previous_data) > 0 else 0
                        
                        yoy = ((current_val - previous_val) / previous_val * 100) if previous_val != 0 else 0
                        analysis[metric] = {
                            'current': current_val,
                            'previous': previous_val,
                            'yoy_growth': f"{yoy:.2f}%",
                            'description': f"同比增长 {yoy:.2f}%" if yoy >= 0 else f"同比下降 {abs(yoy):.2f}%"
                        }
            except:
                pass
        
        return analysis
    
    def _analyze_attribution(self) -> Dict:
        """业务增长/流失归因分析"""
        analysis = {}
        
        # 客户增长的主要驱动因素
        growth_factors = []
        if '新客增长率' in self.data.columns and self.data['新客增长率'].mean() > 0:
            growth_factors.append({'factor': '新客拓展', 'contribution': self.data['新客增长率'].mean()})
        
        if '活动转化率' in self.data.columns and self.data['活动转化率'].mean() > 0:
            growth_factors.append({'factor': '活动转化', 'contribution': self.data['活动转化率'].mean()})
        
        # 客户流失的主要原因
        loss_factors = []
        if '流失率' in self.data.columns and self.data['流失率'].mean() > 0:
            loss_factors.append({'factor': '正常流失', 'contribution': self.data['流失率'].mean()})
        
        analysis['growth_drivers'] = growth_factors
        analysis['loss_reasons'] = loss_factors
        
        return analysis
    
    def _generate_key_insights(self, health, efficiency, growth, execution, trend, comparison, attribution) -> List[str]:
        """
        生成重点洞察结论
        基于多维度分析结果，自动生成战略性结论和建议
        """
        conclusions = []
        priority_queue = []  # 优先级队列
        
        # ========== 客群健康度相关结论 ==========
        if 'value_growth_rate' in health:
            val_growth = health['value_growth_rate']['value']
            if val_growth > 15:
                priority_queue.append((1, f"【优势】价值客户提升强劲，增速为 {val_growth:.2f}%，领先市场水平。建议继续加强价值客户的精准维护和深化合作。"))
            elif val_growth < 5:
                priority_queue.append((2, f"【预警】价值客户提升乏力，增速仅 {val_growth:.2f}%。需要优化客户分层策略，加强中高端客户的产品配置。"))
        
        if 'churn_rate' in health:
            churn = health['churn_rate']['value']
            if churn > 8:
                priority_queue.append((1, f"【紧急】客户流失率高达 {churn:.2f}%，远超行业平均水平。建议立即启动风险客户挽留计划，加强客户关系管理。"))
            elif churn > 5:
                priority_queue.append((2, f"【关注】客户流失率 {churn:.2f}%，存在风险。应增加客户触达频率，改善服务质量。"))
        
        if 'current_account_risk' in health:
            risk = health['current_account_risk']['value']
            if risk > 70:
                priority_queue.append((1, f"【高风险】纯活期客群风险度为 {risk:.2f}%，流动性压力大。需要加快活期向定期/理财产品的转化。"))
        
        if 'critical_customer_improvement' in health:
            crit_improve = health['critical_customer_improvement']['value']
            if crit_improve > 25:
                priority_queue.append((3, f"【亮点】临界客户提升率达 {crit_improve:.2f}%，成功挽留了大量沉睡客户。可复制此经验到其他分支。"))
        
        # ========== 经营效能相关结论 ==========
        if 'branch_efficiency' in efficiency:
            branch_eff = efficiency['branch_efficiency']
            if branch_eff['std'] / branch_eff['mean'] > 0.15:
                priority_queue.append((2, f"【差异】不同网点间效能差异显著，最优网点效能是最低网点的 {(branch_eff['max_value']/branch_eff['min_value']):.2f} 倍。建议标杆分享和经验复制。"))
        
        if 'per_capita_efficiency' in efficiency:
            efficiency_val = efficiency['per_capita_efficiency']['value']
            if efficiency_val < 80:
                priority_queue.append((2, f"【改进】人均效能为 {efficiency_val:.2f}，低于行业基准。建议加强员工培训和激励机制优化。"))
        
        # ========== 增长潜力相关结论 ==========
        if 'new_customer_growth' in growth:
            new_cust = growth['new_customer_growth']['value']
            target = growth['new_customer_growth']['target']
            if new_cust > target:
                priority_queue.append((1, f"【优异】新客增长率 {new_cust:.2f}%，超额完成目标 {target}%，完成度 {(new_cust/target*100):.1f}%。持续保持营销投入力度。"))
            elif new_cust < target * 0.8:
                priority_queue.append((2, f"【不足】新客增长率 {new_cust:.2f}%，未达成目标 {target}%。需要优化获客渠道和产品组合。"))
        
        if 'retention_rate' in growth:
            retention = growth['retention_rate']['value']
            if retention < 80:
                priority_queue.append((2, f"【风险】客户留存率 {retention:.2f}%，低于健康水平。应加强客户关怀，提升服务体验。"))
        
        # ========== 队伍执行力相关结论 ==========
        if 'visit_completion' in execution:
            visit = execution['visit_completion']['value']
            target = execution['visit_completion']['target']
            gap = execution['visit_completion']['gap']
            if gap < -5:
                priority_queue.append((1, f"【严重】面访完成率仅 {visit:.2f}%，低于目标 {target}% 共 {abs(gap):.2f} 个百分点。需加强队伍管理和考核激励。"))
            elif gap < 0:
                priority_queue.append((2, f"【需改进】面访完成率 {visit:.2f}%，尚未达成目标 {target}%。建议强化执行监督和激励机制。"))
        
        if 'counter_card_opening' in execution:
            card_open = execution['counter_card_opening']['value']
            if card_open < 50:
                priority_queue.append((2, f"【薄弱】柜面开卡率仅 {card_open:.2f}%，营销转化能力较弱。需加强柜员培训和激励政策。"))
        
        # ========== 趋势相关结论 ==========
        if '价值提升率' in trend:
            trend_info = trend['价值提升率']
            if trend_info['direction'] == '下降' and float(trend_info['change_rate'].rstrip('%')) < -10:
                priority_queue.append((1, f"【预警】价值提升率呈现下降趋势，环比下降 {abs(float(trend_info['change_rate'].rstrip('%'))):.2f}%。需快速调整策略。"))
        
        if '面访完成率' in trend:
            trend_info = trend['面访完成率']
            if trend_info['direction'] == '下降':
                priority_queue.append((2, f"【关注】面访完成率环比下降，下降幅度 {abs(float(trend_info['change_rate'].rstrip('%'))):.2f}%。需检查执行问题。"))
        
        # ========== 同期对比相关结论 ==========
        for metric, comp_data in comparison.items():
            yoy_growth = float(comp_data['yoy_growth'].rstrip('%'))
            if yoy_growth > 20:
                priority_queue.append((3, f"【增长】{metric}同比增长 {yoy_growth:.2f}%，增长动力强劲。"))
            elif yoy_growth < -15:
                priority_queue.append((1, f"【下滑】{metric}同比下滑 {abs(yoy_growth):.2f}%，需重点关注并制定改进方案。"))
        
        # ========== 归因分析相关结论 ==========
        if attribution['growth_drivers']:
            top_driver = max(attribution['growth_drivers'], key=lambda x: x['contribution'])
            priority_queue.append((3, f"【驱动】客户增长的主要驱动因素是{top_driver['factor']}，贡献率 {top_driver['contribution']:.2f}%。应继续强化此领域。"))
        
        # ========== 整体建议 ==========
        priority_queue.append((0, "【综合建议】基于以上分析，建议：(1)加强风险客户预警和挽留；(2)推动网点标杆经验复制；(3)优化人员配置和激励机制；(4)加强数据驱动的决策管理。"))
        
        # 按优先级排序并生成最终结论
        priority_queue.sort(key=lambda x: x[0])
        for _, conclusion in priority_queue:
            conclusions.append(conclusion)
        
        return conclusions
    
    def export_to_markdown(self, filepath: str):
        """导出为Markdown格式"""
        if not self.insights:
            self.insights = self.generate_report()
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f"# {self.branch_name} 客群运营分析报告\n\n")
            f.write(f"**生成时间**: {self.insights['report_date']}\n\n")
            
            # 重点结论
            f.write("## 📊 重点洞察结论\n\n")
            for i, conclusion in enumerate(self.insights['key_conclusions'], 1):
                f.write(f"{i}. {conclusion}\n\n")
            
            # 客群健康度
            f.write("## 1️⃣ 客群健康度\n\n")
            for key, val in self.insights['customer_health'].items():
                f.write(f"### {key}\n")
                f.write(f"- 数值: {val.get('value', 'N/A')}\n")
                f.write(f"- 状态: {val.get('status', 'N/A')}\n")
                f.write(f"- 说明: {val.get('description', 'N/A')}\n\n")
            
            # 经营效能
            f.write("## 2️⃣ 经营效能\n\n")
            for key, val in self.insights['operational_efficiency'].items():
                f.write(f"### {key}\n")
                if isinstance(val, dict):
                    for k, v in val.items():
                        f.write(f"- {k}: {v}\n")
                f.write("\n")
            
            # 增长潜力
            f.write("## 3️⃣ 增长潜力\n\n")
            for key, val in self.insights['growth_potential'].items():
                f.write(f"### {key}\n")
                if isinstance(val, dict):
                    for k, v in val.items():
                        f.write(f"- {k}: {v}\n")
                f.write("\n")
            
            # 队伍执行力
            f.write("## 4️⃣ 队伍执行力\n\n")
            for key, val in self.insights['team_execution'].items():
                f.write(f"### {key}\n")
                if isinstance(val, dict):
                    for k, v in val.items():
                        f.write(f"- {k}: {v}\n")
                f.write("\n")
    
    def export_to_html(self, filepath: str):
        """导出为HTML格式"""
        if not self.insights:
            self.insights = self.generate_report()
        
        html_content = f"""
        <html>
        <head>
            <meta charset="utf-8">
            <title>{self.branch_name} 客群运营分析报告</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; background-color: #f5f5f5; }}
                h1 {{ color: #333; border-bottom: 3px solid #007bff; padding-bottom: 10px; }}
                h2 {{ color: #007bff; margin-top: 30px; }}
                .conclusion {{ background-color: #fff3cd; padding: 15px; margin: 10px 0; border-left: 4px solid #ffc107; }}
                .metric {{ background-color: #fff; padding: 10px; margin: 10px 0; border-radius: 5px; }}
                .positive {{ color: #28a745; font-weight: bold; }}
                .warning {{ color: #ffc107; font-weight: bold; }}
                .danger {{ color: #dc3545; font-weight: bold; }}
            </style>
        </head>
        <body>
            <h1>{self.branch_name} 客群运营分��报告</h1>
            <p>生成时间: {self.insights['report_date']}</p>
            
            <h2>📊 重点洞察结论</h2>
        """
        
        for conclusion in self.insights['key_conclusions']:
            if '优异' in conclusion or '优势' in conclusion or '亮点' in conclusion:
                status_class = 'positive'
            elif '紧急' in conclusion or '高风险' in conclusion or '严重' in conclusion:
                status_class = 'danger'
            else:
                status_class = 'warning'
            
            html_content += f'<div class="conclusion"><span class="{status_class}">{conclusion}</span></div>\n'
        
        html_content += """
        </body>
        </html>
        """
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)


# 使用示例
if __name__ == "__main__":
    # 示例：加载数据并生成报告
    # data = pd.read_csv('customer_data.csv')
    # generator = CustomerOperationReportGenerator(data, branch_name='北京分行')
    # report = generator.generate_report()
    # 
    # # 导出报告
    # generator.export_to_markdown('report.md')
    # generator.export_to_html('report.html')
    # 
    # print("报告生成完毕！")
    pass