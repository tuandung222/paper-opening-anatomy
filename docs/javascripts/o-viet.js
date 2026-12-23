// Ô viết của trang thử thách: đếm từ, đếm câu, và lưu bản nháp ngay trong trình duyệt.
(() => {
  const khoa = (o) => "thu-thach-" + o.dataset.bai;
  const dem = (o) => {
    const chu = o.value.trim();
    const tu = chu ? chu.split(/\s+/).length : 0;
    const cau = (chu.match(/[.!?](?=\s|$)/g) || []).length;
    o.nextElementSibling.textContent = tu + " từ, " + cau + " câu";
  };
  const doc = (k) => { try { return localStorage.getItem(k); } catch { return null; } };
  const ghi = (k, v) => { try { v ? localStorage.setItem(k, v) : localStorage.removeItem(k); } catch {} };
  const dungO = () => document.querySelectorAll("textarea.viet").forEach((o) => {
    if (o.dataset.xong) return;
    o.dataset.xong = "1";
    o.value = doc(khoa(o)) || "";
    const so = document.createElement("small");
    so.className = "dem";
    o.after(so);
    dem(o);
    o.addEventListener("input", () => { ghi(khoa(o), o.value); dem(o); });
  });
  if (window.document$) document$.subscribe(dungO); else dungO();
})();
