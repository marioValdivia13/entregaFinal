export interface User {
    id: number;
    name: string;
    email: string;
    is_active?: boolean;
    create_at?: string;
}

export interface ApiResponse<T>{
    code: number;
    message: string;
    data: T;
    error?: any;
}

export interface CreateUserDto{
    name: string;
    email: string;
    birth_date?: string;
}

export interface ProcessedUser{
    process_id: string;
    original_name: string;
    original_email: string;
    processed_name: string;
    processed_email: string;
    user_score: number;
    status: string;
    timestamp: string;
}
