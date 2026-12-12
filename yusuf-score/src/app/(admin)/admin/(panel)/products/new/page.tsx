import { repo } from "@/lib/data";
import { requireAdmin } from "@/lib/auth";
import { PageTitle } from "@/components/admin/card";
import { ProductForm } from "@/components/admin/product-form";

export default async function NewProduct() {
  await requireAdmin(); // defence in depth: never rely on the layout/proxy alone
  return (<><PageTitle title="منتج جديد" /><ProductForm categories={await repo().listCategories()} /></>);
}
