import java.util.*;

public class Main {

    // Hàm chuẩn hóa chuỗi
    public static String chuanHoa(String s) {
        s = s.trim().toLowerCase();
        String[] words = s.split("\\s+");
        StringBuilder sb = new StringBuilder();

        for (String word : words) {
            sb.append(Character.toUpperCase(word.charAt(0)))
              .append(word.substring(1))
              .append(" ");
        }

        return sb.toString().trim();
    }

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);
        String input1 = sc.nextLine();
        String input2 = sc.nextLine();

        List<String> list = new ArrayList<>();
        String[] arr = input1.split(",");
        for (String s : arr) {
            list.add(chuanHoa(s));
        }

        System.out.println("Danh sách sản phẩm:");
        System.out.println(list);

        System.out.println("Tổng số sản phẩm: " + list.size());

        if (list.size() % 2 == 1) {
            System.out.println("Sản phẩm ở giữa: " + list.get(list.size() / 2));
        }

        Map<String, Integer> map = new HashMap<>();

        for (String sp : list) {
            map.put(sp, map.getOrDefault(sp, 0) + 1);
        }

        int max = 0;
        for (int value : map.values()) {
            if (value > max) {
                max = value;
            }
        }

        List<String> maxProducts = new ArrayList<>();

        for (String key : map.keySet()) {
            if (map.get(key) == max) {
                maxProducts.add(key);
            }
        }

        Collections.sort(maxProducts);

        System.out.println("Sản phẩm mua nhiều nhất (" + max + " lần):");
        for (String sp : maxProducts) {
            System.out.println(sp);
        }

        input2 = chuanHoa(input2);
        int count = 0;

        for (String sp : list) {
            if (sp.equals(input2)) {
                count++;
            }
        }

        if (count > 0) {
            System.out.println(input2 + " xuất hiện " + count + " lần.");
        } else {
            System.out.println(input2 + " không có trong danh sách.");
        }

        list.add(0, "Bánh Nabati");

        list.remove("Sữa");

        System.out.println("Danh sách sau khi cập nhật:");
        System.out.println(list);

        sc.close();
    }
}