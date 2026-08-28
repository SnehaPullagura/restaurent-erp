export interface Branch {
  id: string;
  organization_id: string;
  brand_id?: string;
  name: string;
  code: string;
  phone?: string;
  email?: string;
  address?: string;
  city?: string;
  state?: string;
  postal_code?: string;
  country: string;
  opening_time?: string;
  closing_time?: string;
  is_active: boolean;
  created_at: string;
}

export interface Brand {
  id: string;
  organization_id: string;
  name: string;
  logo_url?: string;
  description?: string;
  branches: Branch[];
}

export interface Organization {
  id: string;
  name: string;
  legal_name?: string;
  tax_identifier?: string;
  currency: string;
  timezone: string;
  phone?: string;
  email?: string;
  address?: string;
  is_active: boolean;
  brands: Brand[];
  branches: Branch[];
  created_at: string;
}
