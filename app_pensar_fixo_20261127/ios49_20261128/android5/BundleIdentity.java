import com.android.aapt.Resources.XmlAttribute;
import com.android.aapt.Resources.XmlElement;
import com.android.aapt.Resources.XmlNode;
import java.util.HashMap;
import java.util.Map;
import java.util.zip.ZipFile;

class BundleIdentity {
    public static void main(String[] args) throws Exception {
        try (ZipFile zip = new ZipFile(args[0])) {
            XmlElement manifest = XmlNode.parseFrom(zip.getInputStream(
                zip.getEntry("base/manifest/AndroidManifest.xml"))).getElement();
            if (!manifest.getName().equals("manifest")) throw new Exception("Unexpected manifest root");
            Map<String,String> found = new HashMap<>();
            for (XmlAttribute attr : manifest.getAttributeList()) {
                String key = attr.getName();
                boolean target = key.equals("package") ? attr.getNamespaceUri().isEmpty()
                    : (key.equals("versionName") || key.equals("versionCode"))
                    && attr.getNamespaceUri().equals("http://schemas.android.com/apk/res/android");
                if (!target) continue;
                String value = attr.getValue();
                if (value.isEmpty() && attr.hasCompiledItem()) {
                    var item = attr.getCompiledItem();
                    value = key.equals("versionCode") ? Integer.toString(item.getPrim().getIntDecimalValue())
                        : item.getStr().getValue();
                }
                if (found.put(key, value) != null) throw new Exception("Duplicate manifest attribute");
            }
            System.out.println(found.get("package")+" "+found.get("versionName")+" "+found.get("versionCode"));
        }
    }
}
