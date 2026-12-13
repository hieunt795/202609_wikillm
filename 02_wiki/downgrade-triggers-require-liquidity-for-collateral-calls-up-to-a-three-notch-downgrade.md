---
title: downgrade-triggers-require-liquidity-for-collateral-calls-up-to-a-three-notch-downgrade
type: concept
tags: [lcr, basel-iii, liquidity-regulation, cash-outflows, collateral, credit-rating]
sources: [basel_lcr, bcbs144]
status: draft
last_updated: 2026-12-13
part_of: [total-expected-cash-outflows, off-balance-sheet-commitments-and-guarantees-create-contingent-liquidity-demand-that-is-hard-to-model]
governed_by: [lcr-stress-scenario-combines-idiosyncratic-and-market-wide-shocks-over-30-days]
driven_by: [credit-ratings-represent-ordinal-ranking-scales-distorted-by-the-issuer-pays-conflict-and-curse-of-the-commons]
related: [collateral-rehypothecation-chains-amplify-cascading-settlement-delays-across-counterparties, non-level-1-collateral-posted-for-derivatives-needs-a-20-percent-hqla-add-on, excess-uncalled-and-substitutable-collateral-each-count-as-a-100-percent-lcr-outflow]
analogous: [a-rating-downgrade-of-up-to-three-notches-adds-the-full-triggered-calls-to-tt50-lcr-outflows]
---

Hợp đồng phái sinh và các giao dịch khác thường có điều khoản buộc ngân hàng nộp thêm tài sản bảo đảm, cho rút hạn mức dự phòng, hoặc trả sớm nợ hiện có khi ngân hàng bị một tổ chức xếp hạng tín nhiệm được công nhận hạ xếp hạng (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.51, d.1062). LCR gọi đó là điều khoản kích hoạt khi hạ xếp hạng (downgrade trigger) và yêu cầu, với mỗi hợp đồng có điều khoản này, ngân hàng giả định phải nộp 100% tài sản bảo đảm bổ sung hoặc chi 100% dòng tiền ra theo hợp đồng cho mọi mức hạ tới và gồm cả 3 bậc của xếp hạng dài hạn (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.51, d.1062). Quy tắc thuộc khối yêu cầu bổ sung của [[total-expected-cash-outflows|tổng dòng ra dự kiến]].

Điều khoản gắn với xếp hạng ngắn hạn được giả định kích hoạt ở mức xếp hạng dài hạn tương ứng theo tiêu chí xếp hạng đã công bố (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.51, d.1062). Tác động của việc hạ xếp hạng phải tính tới mọi loại tài sản bảo đảm ký quỹ và các điều khoản hợp đồng làm đổi quyền tái thế chấp đối với tài sản bảo đảm không tách biệt (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.51, d.1062); tái thế chấp nằm ở trang [[collateral-rehypothecation-chains-amplify-cascading-settlement-delays-across-counterparties]], và thang xếp hạng mà các điều khoản này dựa vào nằm ở trang [[credit-ratings-represent-ordinal-ranking-scales-distorted-by-the-issuer-pays-conflict-and-curse-of-the-commons]].

Giả định hạ 3 bậc khớp với một hệ quả của [[lcr-stress-scenario-combines-idiosyncratic-and-market-wide-shocks-over-30-days|kịch bản căng thẳng LCR]]. Về phạm vi, hai câu hỏi thường gặp nêu: quy định áp chung cho mọi phái sinh, dù giao dịch OTC hay trên sàn, có bù trừ tập trung hay không, trừ khi nêu rõ khác, còn tài sản Level 1 trong tài khoản tách biệt do đối tác bù trừ trung tâm giữ đứng tên ngân hàng được xử lý theo đoạn 40.52 (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.51 FAQ1, d.1066–1068); và các quy định về tài sản bảo đảm ở đoạn 40.51, 40.52 và 40.56 chỉ áp cho phái sinh và các giao dịch khác chưa được khung LCR xử lý riêng, tức không áp cho tài trợ có bảo đảm và cho vay có bảo đảm (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.51 FAQ2, d.1070–1072). ⚠️ Conflict: cùng câu hỏi này được lặp lại dưới đoạn 40.52 nhưng câu trả lời ở đó ghi các đoạn 40.51, 40.52 và 40.55, không phải 40.56 (basel_lcr, LCR40, Cash outflows – Additional requirements, 40.52 FAQ6, d.1098–1100). Đoạn 40.52 là yêu cầu cộng 20% ở trang [[non-level-1-collateral-posted-for-derivatives-needs-a-20-percent-hqla-add-on]]; ba dòng ra 100% về tài sản bảo đảm ở các đoạn 40.53–40.55 nằm ở trang [[excess-uncalled-and-substitutable-collateral-each-count-as-a-100-percent-lcr-outflow]].

Quy định tương ứng của TT50 nằm ở trang [[a-rating-downgrade-of-up-to-three-notches-adds-the-full-triggered-calls-to-tt50-lcr-outflows]].

Principle 5 trong [[principles-for-sound-liquidity-risk-management-and-supervision|Sound Principles (bcbs144)]] đã đặt yêu cầu cùng loại ở dạng định tính, trong mục Financial derivatives (bcbs144, Principle 5, đoạn 40, d.218–220).

> "A bank should incorporate cash flows related to the repricing, exercise or maturity of financial derivatives contracts in its liquidity risk analysis, including the potential for counterparties to demand additional collateral in an event such as a decline in the bank’s credit rating or creditworthiness or a decline in the price of the underlying asset. Timely confirmation of OTC derivatives transactions is fundamental to such analyses, because unconfirmed trades call into question the accuracy of a bank’s measures of potential exposure." (bcbs144, Principle 5, đoạn 40, d.220)

Dịch: Ngân hàng phải đưa vào phân tích rủi ro thanh khoản các dòng tiền gắn với việc định giá lại, thực hiện hoặc đáo hạn hợp đồng phái sinh tài chính, kể cả khả năng đối tác đòi thêm tài sản bảo đảm khi xảy ra sự kiện như xếp hạng tín nhiệm hoặc chất lượng tín dụng của ngân hàng giảm, hoặc giá tài sản cơ sở giảm. Xác nhận kịp thời giao dịch phái sinh OTC là nền tảng của các phân tích này, vì giao dịch chưa được xác nhận làm mất độ tin cậy của số đo phơi nhiễm tiềm năng (potential exposure) của ngân hàng.

Ý nghĩa: phái sinh tạo hai loại dòng ra. Loại thứ nhất là dòng tiền theo hợp đồng khi định giá lại, thực hiện hoặc đáo hạn. Loại thứ hai là tài sản bảo đảm đối tác gọi thêm khi ngân hàng hoặc tài sản cơ sở xấu đi, tức rơi vào đúng lúc ngân hàng yếu. Yêu cầu xác nhận giao dịch OTC là điều kiện về dữ liệu: giao dịch chưa xác nhận thì chưa chắc ngân hàng nợ đối tác bao nhiêu, do đó số đo dòng ra cũng chưa chắc.

Đoạn 40 nằm trong nhóm phái sinh của [[off-balance-sheet-commitments-and-guarantees-create-contingent-liquidity-demand-that-is-hard-to-model|cầu thanh khoản tiềm tàng ngoại bảng]]. Bcbs144 (2008) chỉ yêu cầu đưa dòng tiền này vào phân tích; LCR lượng hóa phần gọi thêm tài sản bảo đảm thành dòng ra cho mức hạ tới ba bậc như các đoạn trên.
